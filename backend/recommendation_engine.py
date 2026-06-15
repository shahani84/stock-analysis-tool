class RecommendationEngine:
    """
    Rules-based recommendation engine using FREE analysis data
    No AI required - uses predefined rules based on technical, fundamental, and sentiment analysis
    """
    
    # Recommendation rating scale
    RATINGS = {
        'Strong Buy': 5,
        'Buy': 4,
        'Hold': 3,
        'Sell': 2,
        'Strong Sell': 1
    }
    
    def __init__(self, technical_analysis, fundamental_analysis, sentiment_analysis):
        """
        Initialize with analysis results
        """
        self.technical = technical_analysis
        self.fundamental = fundamental_analysis
        self.sentiment = sentiment_analysis
    
    def generate_recommendation(self):
        """
        Generate recommendation based on rules
        """
        bullish_score = 0
        bearish_score = 0
        factors = []
        
        # Technical Analysis Scoring
        tech = self.technical
        
        # Moving Averages (20% weight)
        if tech.get('moving_averages', {}).get('signal') == 'bullish':
            bullish_score += 2
            factors.append('Moving averages bullish (20-day above 50-day)')
        else:
            bearish_score += 2
            factors.append('Moving averages bearish (20-day below 50-day)')
        
        # RSI (15% weight)
        rsi_signal = tech.get('rsi', {}).get('signal')
        if rsi_signal == 'oversold':
            bullish_score += 1.5
            factors.append('RSI oversold - potential bounce')
        elif rsi_signal == 'overbought':
            bearish_score += 1.5
            factors.append('RSI overbought - potential pullback')
        
        # MACD (15% weight)
        if tech.get('macd', {}).get('signal') == 'bullish':
            bullish_score += 1.5
            factors.append('MACD bullish crossover')
        elif tech.get('macd', {}).get('signal') == 'bearish':
            bearish_score += 1.5
            factors.append('MACD bearish crossover')
        
        # Bollinger Bands (10% weight)
        bb_signal = tech.get('bollinger_bands', {}).get('signal')
        if bb_signal == 'oversold':
            bullish_score += 1
            factors.append('Price touching lower Bollinger Band')
        elif bb_signal == 'overbought':
            bearish_score += 1
            factors.append('Price touching upper Bollinger Band')
        
        # Price Momentum (10% weight)
        momentum = tech.get('momentum', {}).get('momentum_pct', 0)
        if momentum > 3:
            bullish_score += 1
            factors.append(f'Strong upward momentum (+{momentum:.2f}%)')
        elif momentum < -3:
            bearish_score += 1
            factors.append(f'Strong downward momentum ({momentum:.2f}%)')
        
        # Fundamental Analysis Scoring (20% weight)
        fund = self.fundamental
        
        pe_assessment = fund.get('valuation', {}).get('pe_assessment')
        if pe_assessment == 'undervalued':
            bullish_score += 2
            factors.append('Stock undervalued on P/E basis')
        elif pe_assessment == 'overvalued':
            bearish_score += 2
            factors.append('Stock overvalued on P/E basis')
        
        beta = fund.get('risk', {}).get('beta')
        if beta and beta < 1:
            bullish_score += 0.5
            factors.append('Low volatility (Beta < 1)')
        elif beta and beta > 2:
            bearish_score += 0.5
            factors.append('High volatility (Beta > 2)')
        
        # Sentiment Analysis Scoring (25% weight)
        sent = self.sentiment
        articles_analyzed = sent.get('articles_analyzed', 0)
        
        if articles_analyzed > 0:
            overall_sentiment = sent.get('overall_sentiment')
            sentiment_score = sent.get('overall_score', 0)
            
            if overall_sentiment == 'positive':
                bullish_score += 2.5
                factors.append(f'Positive news sentiment ({articles_analyzed} articles analyzed)')
            elif overall_sentiment == 'negative':
                bearish_score += 2.5
                factors.append(f'Negative news sentiment ({articles_analyzed} articles analyzed)')
            else:
                # For neutral, add small weight based on score direction
                if sentiment_score > 0:
                    bullish_score += 0.5
                    factors.append('Slightly positive news sentiment')
                elif sentiment_score < 0:
                    bearish_score += 0.5
                    factors.append('Slightly negative news sentiment')
        else:
            factors.append('Insufficient news data for sentiment analysis')
        
        # Generate recommendation
        recommendation, outlook, confidence = self._calculate_recommendation(
            bullish_score, bearish_score
        )
        
        explanation = self._generate_explanation(recommendation, bullish_score, bearish_score)
        
        return {
            'recommendation': recommendation,
            'outlook': outlook,
            'confidence': confidence,
            'explanation': explanation,
            'key_factors': factors,
            'bullish_score': round(bullish_score, 2),
            'bearish_score': round(bearish_score, 2)
        }
    
    def _calculate_recommendation(self, bullish_score, bearish_score):
        """
        Calculate recommendation based on scores
        """
        total_score = bullish_score + bearish_score
        bullish_percentage = (bullish_score / total_score * 100) if total_score > 0 else 50
        
        # Determine outlook and recommendation
        if bullish_percentage > 70:
            outlook = 'Bullish'
            confidence = min(bullish_percentage - 50, 95)
        elif bullish_percentage > 55:
            outlook = 'Slightly Bullish'
            confidence = min(bullish_percentage - 50, 95)
        elif bullish_percentage < 30:
            outlook = 'Bearish'
            confidence = min(100 - bullish_percentage, 95)
        elif bullish_percentage < 45:
            outlook = 'Slightly Bearish'
            confidence = min(100 - bullish_percentage, 95)
        else:
            outlook = 'Neutral'
            confidence = 50
        
        # Map outlook to recommendation
        if bullish_percentage > 75:
            recommendation = 'Strong Buy'
        elif bullish_percentage > 60:
            recommendation = 'Buy'
        elif bullish_percentage > 55:
            recommendation = 'Hold'
        elif bullish_percentage > 40:
            recommendation = 'Hold'
        elif bullish_percentage > 25:
            recommendation = 'Sell'
        else:
            recommendation = 'Strong Sell'
        
        return recommendation, outlook, round(confidence)
    
    def _generate_explanation(self, recommendation, bullish_score, bearish_score):
        """
        Generate explanation for recommendation
        """
        total_score = bullish_score + bearish_score
        ratio = bullish_score / bearish_score if bearish_score > 0 else bullish_score
        
        explanations = {
            'Strong Buy': f"Multiple bullish signals detected. Technical indicators show strong upward momentum with positive sentiment and favorable valuation metrics. (Bullish Score: {bullish_score:.1f}, Bearish: {bearish_score:.1f})",
            'Buy': f"Overall bullish outlook with positive technical indicators and sentiment. Consider accumulating positions on any pullbacks. (Bullish Score: {bullish_score:.1f}, Bearish: {bearish_score:.1f})",
            'Hold': f"Mixed signals with roughly equal bullish and bearish indicators. Monitor for clearer directional bias before making moves. (Bullish Score: {bullish_score:.1f}, Bearish: {bearish_score:.1f})",
            'Sell': f"More bearish than bullish signals. Technical indicators suggest weakness and sentiment is negative. Consider reducing exposure. (Bullish Score: {bullish_score:.1f}, Bearish: {bearish_score:.1f})",
            'Strong Sell': f"Strong bearish signals across multiple indicators. Negative sentiment and deteriorating technicals suggest caution. Consider avoiding or shorting. (Bullish Score: {bullish_score:.1f}, Bearish: {bearish_score:.1f})"
        }
        
        return explanations.get(recommendation, 'Unable to generate recommendation')
    
    def get_full_recommendation(self):
        """
        Get complete recommendation package
        """
        rec = self.generate_recommendation()
        recommendation = rec['recommendation']
        
        # Determine color class
        if recommendation == 'Strong Buy':
            color = 'strong-buy'
        elif recommendation == 'Buy':
            color = 'buy'
        elif recommendation == 'Hold':
            color = 'hold'
        elif recommendation == 'Sell':
            color = 'sell'
        else:  # Strong Sell
            color = 'strong-sell'
        
        return {
            'recommendation': recommendation,
            'rating': self.RATINGS.get(recommendation, 3),
            'outlook': rec['outlook'],
            'confidence': f"{rec['confidence']}%",
            'explanation': rec['explanation'],
            'key_factors': rec['key_factors'],
            'color_class': color,
            'disclaimer': '⚠️ This analysis is for educational purposes only and should not be considered financial advice. Always conduct your own research.'
        }
