from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import re

class SentimentAnalyzer:
    """Analyzes sentiment of news articles using free open-source NLP"""
    
    def __init__(self):
        self.vader_analyzer = SentimentIntensityAnalyzer()
    
    def analyze_text(self, text):
        """
        Analyze sentiment using both VADER and TextBlob (both FREE/open-source)
        Returns combined sentiment analysis
        """
        if not text:
            return {'sentiment': 'neutral', 'score': 0, 'confidence': 0}
        
        # VADER Sentiment Analysis (open-source)
        vader_scores = self.vader_analyzer.polarity_scores(text)
        vader_compound = vader_scores['compound']
        
        # TextBlob Sentiment Analysis (open-source)
        blob = TextBlob(text)
        textblob_polarity = blob.sentiment.polarity
        
        # Combined score (average of both methods)
        combined_score = (vader_compound + textblob_polarity) / 2
        
        # Determine sentiment label and confidence
        if combined_score > 0.1:
            sentiment = 'positive'
            confidence = min(abs(combined_score) * 100, 95)
        elif combined_score < -0.1:
            sentiment = 'negative'
            confidence = min(abs(combined_score) * 100, 95)
        else:
            sentiment = 'neutral'
            confidence = (1 - abs(combined_score)) * 80
        
        return {
            'sentiment': sentiment,
            'score': round(combined_score, 3),
            'confidence': round(confidence, 1),
            'vader_compound': round(vader_compound, 3),
            'textblob_polarity': round(textblob_polarity, 3)
        }
    
    def analyze_articles(self, articles):
        """
        Analyze sentiment of multiple articles
        """
        if not articles:
            return {
                'articles_analyzed': 0,
                'overall_sentiment': 'neutral',
                'overall_score': 0,
                'positive_count': 0,
                'neutral_count': 0,
                'negative_count': 0,
                'sentiment_distribution': {'positive': 0, 'neutral': 0, 'negative': 0},
                'article_sentiments': []
            }
        
        article_sentiments = []
        positive_count = 0
        neutral_count = 0
        negative_count = 0
        total_score = 0
        
        for article in articles:
            # Analyze title and description combined
            text = f"{article.get('title', '')} {article.get('description', '')}"
            sentiment_analysis = self.analyze_text(text)
            
            article_sentiments.append({
                'title': article.get('title'),
                'source': article.get('source'),
                'published_at': article.get('published_at'),
                'url': article.get('url'),
                'sentiment': sentiment_analysis['sentiment'],
                'score': sentiment_analysis['score'],
                'confidence': sentiment_analysis['confidence']
            })
            
            total_score += sentiment_analysis['score']
            
            if sentiment_analysis['sentiment'] == 'positive':
                positive_count += 1
            elif sentiment_analysis['sentiment'] == 'neutral':
                neutral_count += 1
            else:
                negative_count += 1
        
        # Calculate overall sentiment
        avg_score = total_score / len(articles)
        
        if avg_score > 0.15:
            overall_sentiment = 'positive'
        elif avg_score < -0.15:
            overall_sentiment = 'negative'
        else:
            overall_sentiment = 'neutral'
        
        return {
            'articles_analyzed': len(articles),
            'overall_sentiment': overall_sentiment,
            'overall_score': round(avg_score, 3),
            'positive_count': positive_count,
            'neutral_count': neutral_count,
            'negative_count': negative_count,
            'sentiment_distribution': {
                'positive': round((positive_count / len(articles)) * 100, 1),
                'neutral': round((neutral_count / len(articles)) * 100, 1),
                'negative': round((negative_count / len(articles)) * 100, 1)
            },
            'article_sentiments': article_sentiments
        }
    
    def get_sentiment_label(self, score):
        """
        Convert score to readable sentiment label
        """
        if score > 0.3:
            return 'Very Positive'
        elif score > 0.1:
            return 'Positive'
        elif score > -0.1:
            return 'Neutral'
        elif score > -0.3:
            return 'Negative'
        else:
            return 'Very Negative'
