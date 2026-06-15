import yfinance as yf
import json
import os
from datetime import datetime, timedelta
from config import Config

class DataFetcher:
    """Fetches stock data and news from free APIs"""
    
    def __init__(self):
        self.cache_dir = Config.CACHE_DIR
        self.cache_file = Config.CACHE_FILE
        self.ensure_cache_dir()
    
    def ensure_cache_dir(self):
        """Ensure cache directory exists"""
        if not os.path.exists(self.cache_dir):
            os.makedirs(self.cache_dir)
    
    def get_stock_quote(self, ticker):
        """
        Fetch current stock quote using yfinance (FREE)
        """
        try:
            stock = yf.Ticker(ticker)
            info = stock.info
            
            # Get latest price
            current_data = stock.history(period='1d')
            if current_data.empty:
                return None
            
            latest = current_data.iloc[-1]
            previous = current_data.iloc[-2] if len(current_data) > 1 else latest
            
            change = latest['Close'] - previous['Close']
            change_percent = (change / previous['Close']) * 100 if previous['Close'] != 0 else 0
            
            return {
                'symbol': ticker,
                'price': float(latest['Close']),
                'change': float(change),
                'change_percent': f"{change_percent:+.2f}%",
                'volume': int(latest['Volume']),
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            print(f"Error fetching stock quote: {e}")
            return None
    
    def get_stock_daily_data(self, ticker, days=60):
        """
        Fetch daily stock data using yfinance (FREE)
        """
        try:
            stock = yf.Ticker(ticker)
            hist = stock.history(period=f'{days}d')
            
            if hist.empty:
                return []
            
            daily_data = []
            for date, row in hist.iterrows():
                daily_data.append({
                    'date': date.strftime('%Y-%m-%d'),
                    'open': float(row['Open']),
                    'high': float(row['High']),
                    'low': float(row['Low']),
                    'close': float(row['Close']),
                    'volume': int(row['Volume'])
                })
            
            return daily_data
        except Exception as e:
            print(f"Error fetching daily data: {e}")
            return []
    
    def get_company_overview(self, ticker):
        """
        Fetch company overview using yfinance (FREE)
        """
        try:
            stock = yf.Ticker(ticker)
            info = stock.info
            
            return {
                'symbol': info.get('symbol'),
                'name': info.get('longName'),
                'sector': info.get('sector'),
                'industry': info.get('industry'),
                'pe_ratio': info.get('trailingPE', 'N/A'),
                'eps': info.get('trailingEps', 'N/A'),
                'market_cap': info.get('marketCap', 'N/A'),
                'fifty_two_week_high': info.get('fiftyTwoWeekHigh', 'N/A'),
                'fifty_two_week_low': info.get('fiftyTwoWeekLow', 'N/A'),
                'dividend_yield': info.get('dividendYield', 'N/A'),
                'beta': info.get('beta', 'N/A')
            }
        except Exception as e:
            print(f"Error fetching company overview: {e}")
            return None
    
    def get_news(self, ticker, days=7):
        """
        Fetch latest news articles using NewsAPI (FREE tier)
        """
        if not Config.NEWS_API_KEY:
            print("Warning: NEWS_API_KEY not configured. News analysis disabled.")
            return []
        
        # Calculate date range
        from_date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
        to_date = datetime.now().strftime('%Y-%m-%d')
        
        params = {
            'q': ticker,
            'from': from_date,
            'to': to_date,
            'sortBy': 'publishedAt',
            'language': 'en',
            'apikey': Config.NEWS_API_KEY,
            'pageSize': Config.MAX_NEWS_ARTICLES
        }
        
        try:
            import requests
            response = requests.get(Config.NEWS_API_BASE_URL, params=params)
            data = response.json()
            
            if data.get('status') == 'ok' and 'articles' in data:
                articles = []
                for article in data['articles'][:Config.MAX_NEWS_ARTICLES]:
                    articles.append({
                        'title': article.get('title'),
                        'description': article.get('description'),
                        'url': article.get('url'),
                        'source': article.get('source', {}).get('name'),
                        'published_at': article.get('publishedAt'),
                        'content': article.get('content')
                    })
                return articles
            return []
        except Exception as e:
            print(f"Error fetching news: {e}")
            return []
    
    def cache_analysis(self, ticker, analysis_data):
        """
        Cache analysis results for performance
        """
        try:
            cache = {}
            if os.path.exists(self.cache_file):
                with open(self.cache_file, 'r') as f:
                    cache = json.load(f)
            
            cache[ticker] = {
                'data': analysis_data,
                'timestamp': datetime.now().isoformat()
            }
            
            with open(self.cache_file, 'w') as f:
                json.dump(cache, f, indent=2)
        except Exception as e:
            print(f"Error caching analysis: {e}")
    
    def get_cached_analysis(self, ticker):
        """
        Retrieve cached analysis if still valid
        """
        try:
            if not os.path.exists(self.cache_file):
                return None
            
            with open(self.cache_file, 'r') as f:
                cache = json.load(f)
            
            if ticker in cache:
                cached_time = datetime.fromisoformat(cache[ticker]['timestamp'])
                if (datetime.now() - cached_time).total_seconds() < Config.CACHE_DURATION:
                    return cache[ticker]['data']
            
            return None
        except Exception as e:
            print(f"Error retrieving cached analysis: {e}")
            return None
