# Stock Analysis Tool

An intelligent stock analysis dashboard that fetches real-time market data, analyzes sentiment, and provides investment recommendations using **100% free and open-source APIs**.

## Features

- **Real-time Stock Data**: Fetches current price, volume, and historical data (yfinance)
- **Latest Market News**: Automatically retrieves relevant news articles (newsapi.org free tier)
- **Sentiment Analysis**: Analyzes news sentiment using open-source NLP (VADER, TextBlob)
- **Technical Analysis**: Moving averages, RSI, MACD, Bollinger Bands
- **Fundamental Analysis**: P/E ratio, market cap, dividend yield
- **Rules-Based Recommendations**: Uses predefined rules + sentiment + technical analysis
- **Probability-Based Outlook**: Bullish/Neutral/Bearish with confidence levels
- **Interactive Dashboard**: Clean, auto-updating HTML interface
- **Investment Ratings**: Strong Buy, Buy, Hold, Sell, Strong Sell

## 100% Free APIs Used

- **yfinance** - Yahoo Finance data (FREE, no key required)
- **newsapi.org** - News API (FREE tier: 100 requests/day)
- **VADER Sentiment** - Open-source NLP library (FREE)
- **TextBlob** - Text processing (FREE)
- **TA-Lib** - Technical analysis (FREE)

## Project Structure

```
stock-analysis-tool/
├── backend/
│   ├── app.py                 # Flask application
│   ├── config.py              # Configuration settings
│   ├── requirements.txt        # Python dependencies
│   ├── data_fetcher.py        # Market data fetching
│   ├── sentiment_analyzer.py  # News sentiment analysis
│   ├── technical_analysis.py  # Technical indicators
│   ├── fundamental_analysis.py# Fundamental metrics
│   └── recommendation_engine.py# Rules-based recommendations
├── frontend/
│   ├── index.html             # Main dashboard
│   ├── css/
│   │   └── style.css          # Dashboard styling
│   └── js/
│       └── dashboard.js       # Interactive functionality
├── data/
│   └── cache.json             # Cached data
├── .env.example               # Environment variables template
└── setup.sh                   # Setup script
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/shahani84/stock-analysis-tool.git
cd stock-analysis-tool
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
cd backend
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
```

5. Add your (free) API key to `.env`:
   - `NEWS_API_KEY`: Get free key from https://newsapi.org/ (100 requests/day)
   - Other APIs are completely free with no keys needed

6. Run the application:
```bash
cd backend
python app.py
```

7. Open your browser and navigate to `http://localhost:5000`

## Free API Keys Required

- **NewsAPI** (https://newsapi.org/) - Free tier: 100 requests/day, no credit card
- **yfinance** - No key required (FREE)
- **VADER & TextBlob** - No key required (open-source)

## Usage

1. Enter a stock ticker (e.g., AAPL, GOOGL, MSFT)
2. Click "Analyze"
3. View the comprehensive analysis including:
   - Current stock price and key metrics
   - Latest news with sentiment analysis
   - Technical indicators
   - Fundamental analysis
   - Rule-based recommendation with confidence level
   - Investment rating and explanation

## How It Works

### Data Collection
- Fetches real-time stock data from Yahoo Finance (via yfinance)
- Retrieves latest news from NewsAPI free tier
- Caches results for performance (5 min default)

### Analysis Pipeline

1. **Technical Analysis**: 
   - Moving averages (20/50 day)
   - RSI (Relative Strength Index)
   - MACD (Moving Average Convergence Divergence)
   - Bollinger Bands
   - Price momentum

2. **Fundamental Analysis**: 
   - P/E ratio assessment
   - Market cap
   - Beta (volatility)
   - Dividend yield

3. **Sentiment Analysis**: 
   - VADER sentiment scoring
   - TextBlob polarity analysis
   - News article classification
   - Overall sentiment distribution

4. **Recommendation Engine**:
   - Combines all signals using predefined rules
   - Generates probability-based outlook
   - Assigns confidence level
   - Provides investment rating

### Recommendations
- **Probability-based outlook** (Bullish/Neutral/Bearish)
- **Confidence level** (0-100%)
- **Investment rating** (Strong Buy to Strong Sell)
- **Supporting explanation** with key factors

## Important Disclaimer

**This tool is for educational and informational purposes only.** It does not provide financial advice. Stock market predictions are inherently uncertain. Always:
- Conduct your own research
- Consult with a financial advisor
- Never invest based solely on this tool's recommendations
- Understand the risks involved in stock market investments

## Technologies Used

- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **APIs**: yfinance (FREE), NewsAPI (FREE), Yahoo Finance (FREE)
- **Data Analysis**: Pandas, NumPy, TA-Lib
- **NLP**: VADER Sentiment Analyzer, TextBlob
- **Caching**: Built-in JSON cache

## Rate Limits & Considerations

- **yfinance**: No rate limits (Yahoo Finance)
- **NewsAPI**: 100 requests/day (free tier)
- **Local cache**: 5 minutes (configurable)

## Cost

**$0** - Completely free to run!

## License

MIT License - See LICENSE file for details

## Support

For issues or feature requests, please open a GitHub issue.
