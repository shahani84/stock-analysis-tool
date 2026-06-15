import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Application configuration"""
    
    # API Keys - Only NewsAPI requires a key (free tier)
    NEWS_API_KEY = os.getenv('NEWS_API_KEY')
    
    # Flask Configuration
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    DEBUG = FLASK_ENV == 'development'
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
    
    # Application Settings
    CACHE_DURATION = int(os.getenv('CACHE_DURATION', 300))
    MAX_NEWS_ARTICLES = int(os.getenv('MAX_NEWS_ARTICLES', 10))
    TECHNICAL_PERIOD = int(os.getenv('TECHNICAL_PERIOD', 50))
    
    # API Endpoints
    NEWS_API_BASE_URL = 'https://newsapi.org/v2/everything'
    
    # Cache Settings
    CACHE_DIR = 'data'
    CACHE_FILE = os.path.join(CACHE_DIR, 'cache.json')
    
    @staticmethod
    def validate_config():
        """Validate that all required configuration is present"""
        if not Config.NEWS_API_KEY:
            print("Warning: NEWS_API_KEY not set in .env file")
            print("Get a free key from https://newsapi.org/")
            return False
        return True
