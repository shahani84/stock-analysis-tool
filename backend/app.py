from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from config import Config
from data_fetcher import DataFetcher
from sentiment_analyzer import SentimentAnalyzer
from technical_analysis import TechnicalAnalysis
from fundamental_analysis import FundamentalAnalysis
from recommendation_engine import RecommendationEngine
import logging

# Initialize Flask app
app = Flask(__name__, template_folder='../frontend', static_folder='../frontend')
CORS(app)
app.config.from_object(Config)

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize components
data_fetcher = DataFetcher()
sentiment_analyzer = SentimentAnalyzer()

@app.route('/')
def index():
    """Serve the main dashboard"""
    return render_template('index.html')

@app.route('/api/analyze', methods=['POST'])
def analyze_stock():
    """
    Main API endpoint for stock analysis
    Uses only FREE APIs and open-source analysis
    """
    try:
        data = request.json
        ticker = data.get('ticker', '').upper().strip()
        
        if not ticker:
            return jsonify({'error': 'Ticker symbol is required'}), 400
        
        logger.info(f"Analyzing stock: {ticker}")
        
        # Check cache first
        cached_analysis = data_fetcher.get_cached_analysis(ticker)
        if cached_analysis:
            logger.info(f"Returning cached analysis for {ticker}")
            return jsonify(cached_analysis), 200
        
        # Fetch data using FREE APIs
        logger.info(f"Fetching data for {ticker} using yfinance (FREE)...")
        stock_quote = data_fetcher.get_stock_quote(ticker)
        if not stock_quote:
            return jsonify({'error': f'Stock ticker {ticker} not found'}), 404
        
        daily_data = data_fetcher.get_stock_daily_data(ticker)
        if not daily_data or len(daily_data) < 20:
            return jsonify({'error': f'Insufficient historical data for {ticker}'}), 400
        
        company_overview = data_fetcher.get_company_overview(ticker)
        
        # Fetch news using FREE API
        logger.info(f"Fetching news for {ticker} using NewsAPI (FREE tier)...")
        news_articles = data_fetcher.get_news(ticker)
        
        # Perform analysis using FREE open-source libraries
        logger.info(f"Performing technical analysis (Pandas/NumPy - FREE)...")
        tech_analysis = TechnicalAnalysis(daily_data)
        technical_results = tech_analysis.get_all_indicators()
        
        logger.info(f"Performing fundamental analysis (FREE data)...")
        fund_analysis = FundamentalAnalysis(company_overview or {})
        fundamental_results = fund_analysis.get_all_analysis()
        
        logger.info(f"Performing sentiment analysis (VADER/TextBlob - FREE)...")
        sentiment_results = sentiment_analyzer.analyze_articles(news_articles)
        
        logger.info(f"Generating rules-based recommendation (FREE algorithm)...")
        recommendation_engine = RecommendationEngine(
            technical_results,
            fundamental_results,
            sentiment_results
        )
        recommendation_results = recommendation_engine.get_full_recommendation()
        
        # Compile complete analysis
        analysis_result = {
            'ticker': ticker,
            'timestamp': stock_quote['timestamp'],
            'stock_info': stock_quote,
            'company_overview': company_overview,
            'technical_analysis': technical_results,
            'fundamental_analysis': fundamental_results,
            'sentiment_analysis': sentiment_results,
            'recommendation': recommendation_results,
            'news_count': len(news_articles),
            'apis_used': {
                'stock_data': 'yfinance (FREE)',
                'news': 'NewsAPI (FREE tier)',
                'analysis': 'Open-source (VADER, TextBlob, Pandas, NumPy - ALL FREE)',
                'recommendation': 'Rules-based engine (FREE)'
            }
        }
        
        # Cache the analysis
        data_fetcher.cache_analysis(ticker, analysis_result)
        
        logger.info(f"Analysis complete for {ticker} - All FREE APIs used!")
        return jsonify(analysis_result), 200
    
    except Exception as e:
        logger.error(f"Error during analysis: {e}", exc_info=True)
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """
    Health check endpoint
    """
    config_valid = Config.validate_config()
    return jsonify({
        'status': 'healthy' if config_valid else 'warning',
        'config_valid': config_valid,
        'apis_free': True,
        'message': 'All APIs are FREE - No paid services required!'
    }), 200

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    logger.info("Starting Stock Analysis Tool - 100% FREE VERSION")
    logger.info("All APIs are FREE and open-source!")
    Config.validate_config()
    app.run(debug=Config.DEBUG, host='0.0.0.0', port=5000)
