// Stock Analysis Dashboard

const API_BASE = 'http://localhost:5000/api';

// DOM Elements
const tickerInput = document.getElementById('tickerInput');
const analyzeBtn = document.getElementById('analyzeBtn');
const loadingSpinner = document.getElementById('loadingSpinner');
const errorMessage = document.getElementById('errorMessage');
const mainContent = document.getElementById('mainContent');

// Event Listeners
analyzeBtn.addEventListener('click', analyzeStock);
tickerInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') analyzeStock();
});

/**
 * Main analysis function
 */
async function analyzeStock() {
    const ticker = tickerInput.value.trim().toUpperCase();
    
    if (!ticker) {
        showError('Please enter a stock ticker');
        return;
    }
    
    // Reset UI
    clearError();
    mainContent.classList.add('hidden');
    loadingSpinner.classList.remove('hidden');
    analyzeBtn.disabled = true;
    analyzeBtn.textContent = 'Analyzing...';
    
    try {
        const response = await fetch(`${API_BASE}/analyze`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ ticker })
        });
        
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || 'Analysis failed');
        }
        
        const data = await response.json();
        displayAnalysis(data);
        
    } catch (error) {
        showError(error.message);
    } finally {
        loadingSpinner.classList.add('hidden');
        analyzeBtn.disabled = false;
        analyzeBtn.textContent = 'Analyze';
    }
}

/**
 * Display analysis results
 */
function displayAnalysis(data) {
    // Stock Info
    document.getElementById('ticker').textContent = data.ticker;
    document.getElementById('price').textContent = `$${data.stock_info.price.toFixed(2)}`;
    document.getElementById('change').textContent = `${data.stock_info.change.toFixed(2)} (${data.stock_info.change_percent})`;
    document.getElementById('volume').textContent = formatNumber(data.stock_info.volume);
    
    // Recommendation
    displayRecommendation(data.recommendation);
    
    // Technical Analysis
    displayTechnicalAnalysis(data.technical_analysis);
    
    // Fundamental Analysis
    displayFundamentalAnalysis(data.fundamental_analysis);
    
    // Sentiment Analysis
    displaySentimentAnalysis(data.sentiment_analysis);
    
    // Show main content
    mainContent.classList.remove('hidden');
    
    // Scroll to results
    mainContent.scrollIntoView({ behavior: 'smooth' });
}

/**
 * Display investment recommendation
 */
function displayRecommendation(recommendation) {
    const rating = recommendation.recommendation;
    const colorClass = recommendation.color_class;
    
    // Update recommendation rating box
    const ratingDiv = document.getElementById('recommendationRating');
    ratingDiv.innerHTML = `
        <div class="rating-value ${colorClass}">${rating}</div>
        <div class="rating-label">${getRatingDescription(rating)}</div>
    `;
    
    // Update recommendation details
    document.getElementById('recommendation').textContent = rating;
    document.getElementById('recommendation').className = `value recommendation-value ${colorClass}`;
    
    // Update outlook
    const outlookContainer = document.getElementById('outlook');
    outlookContainer.innerHTML = `
        <span class="outlook-value">${recommendation.outlook}</span>
        <span class="confidence-badge">${recommendation.confidence} Confidence</span>
    `;
    
    // Update explanation
    document.getElementById('explanation').textContent = recommendation.explanation;
    
    // Update key factors
    const factorsList = document.getElementById('keyFactors');
    factorsList.innerHTML = '';
    recommendation.key_factors.forEach(factor => {
        const li = document.createElement('li');
        li.textContent = factor;
        factorsList.appendChild(li);
    });
}

/**
 * Display technical analysis
 */
function displayTechnicalAnalysis(technical) {
    // Moving Averages
    const ma = technical.moving_averages;
    document.getElementById('maSignal').textContent = ma.signal.toUpperCase();
    document.getElementById('maSignal').className = `signal ${ma.signal}`;
    document.getElementById('sma20').textContent = ma.sma_20 ? `$${ma.sma_20.toFixed(2)}` : 'N/A';
    document.getElementById('sma50').textContent = ma.sma_50 ? `$${ma.sma_50.toFixed(2)}` : 'N/A';
    
    // RSI
    const rsi = technical.rsi;
    document.getElementById('rsiValue').textContent = rsi.rsi ? rsi.rsi.toFixed(2) : 'N/A';
    document.getElementById('rsiValue').className = `signal ${rsi.signal}`;
    document.getElementById('rsiInterpretation').textContent = rsi.interpretation;
    
    // MACD
    const macd = technical.macd;
    document.getElementById('macdSignal').textContent = macd.signal.toUpperCase();
    document.getElementById('macdSignal').className = `signal ${macd.signal}`;
    document.getElementById('macdValue').textContent = macd.macd ? macd.macd.toFixed(4) : 'N/A';
    document.getElementById('macdSignalValue').textContent = macd.signal_line ? macd.signal_line.toFixed(4) : 'N/A';
    
    // Bollinger Bands
    const bb = technical.bollinger_bands;
    document.getElementById('bbSignal').textContent = bb.signal.toUpperCase();
    document.getElementById('bbSignal').className = `signal ${bb.signal}`;
    document.getElementById('bbUpper').textContent = bb.upper_band ? `$${bb.upper_band.toFixed(2)}` : 'N/A';
    document.getElementById('bbMiddle').textContent = bb.middle_band ? `$${bb.middle_band.toFixed(2)}` : 'N/A';
    document.getElementById('bbLower').textContent = bb.lower_band ? `$${bb.lower_band.toFixed(2)}` : 'N/A';
}

/**
 * Display fundamental analysis
 */
function displayFundamentalAnalysis(fundamental) {
    const valuation = fundamental.valuation;
    const risk = fundamental.risk;
    
    document.getElementById('companyName').textContent = fundamental.company_name || 'N/A';
    document.getElementById('sector').textContent = fundamental.sector || 'N/A';
    document.getElementById('peRatio').textContent = valuation.pe_ratio ? valuation.pe_ratio.toFixed(2) : 'N/A';
    document.getElementById('eps').textContent = valuation.eps ? valuation.eps.toFixed(2) : 'N/A';
    document.getElementById('marketCap').textContent = valuation.market_cap || 'N/A';
    document.getElementById('beta').textContent = risk.beta ? risk.beta.toFixed(2) : 'N/A';
    
    // Risk level badge
    const riskBadge = document.getElementById('riskLevel');
    riskBadge.textContent = risk.risk_level ? risk.risk_level.toUpperCase() : 'N/A';
    riskBadge.className = `risk-badge ${risk.risk_level}`;
    
    document.getElementById('dividendYield').textContent = valuation.dividend_yield_pct ? `${valuation.dividend_yield_pct.toFixed(2)}%` : 'N/A';
}

/**
 * Display sentiment analysis
 */
function displaySentimentAnalysis(sentiment) {
    const distribution = sentiment.sentiment_distribution;
    
    // Overview stats
    const sentimentBadge = document.getElementById('overallSentiment');
    sentimentBadge.textContent = sentiment.overall_sentiment.toUpperCase();
    sentimentBadge.className = `sentiment-badge ${sentiment.overall_sentiment}`;
    
    document.getElementById('sentimentScore').textContent = sentiment.overall_score.toFixed(3);
    document.getElementById('articlesCount').textContent = sentiment.articles_analyzed;
    
    // Distribution bars
    document.getElementById('positiveCount').textContent = `${distribution.positive.toFixed(1)}%`;
    document.getElementById('neutralCount').textContent = `${distribution.neutral.toFixed(1)}%`;
    document.getElementById('negativeCount').textContent = `${distribution.negative.toFixed(1)}%`;
    
    // Distribution bar widths
    document.querySelectorAll('.sentiment-bar').forEach((bar, index) => {
        const percentages = [distribution.positive, distribution.neutral, distribution.negative];
        bar.style.width = `${Math.max(percentages[index], 10)}%`;
    });
    
    // Articles
    displayArticles(sentiment.article_sentiments);
}

/**
 * Display news articles
 */
function displayArticles(articles) {
    const container = document.getElementById('articlesContainer');
    container.innerHTML = '';
    
    if (!articles || articles.length === 0) {
        container.innerHTML = '<p style="color: var(--dark-gray);">No articles found</p>';
        return;
    }
    
    articles.forEach(article => {
        const articleDiv = document.createElement('div');
        articleDiv.className = 'article-item';
        
        const publishedAt = new Date(article.published_at).toLocaleDateString('en-US', {
            month: 'short',
            day: 'numeric',
            hour: '2-digit',
            minute: '2-digit'
        });
        
        articleDiv.innerHTML = `
            <h4>${article.title}</h4>
            <p>${article.description || 'No description available'}</p>
            <div class="article-meta">
                <span>${article.source}</span>
                <span>${publishedAt}</span>
                <span class="article-sentiment ${article.sentiment}">${article.sentiment.toUpperCase()} (${article.score.toFixed(2)})</span>
            </div>
        `;
        
        container.appendChild(articleDiv);
    });
}

/**
 * Get rating description
 */
function getRatingDescription(rating) {
    const descriptions = {
        'Strong Buy': '🚀 Highly Recommended',
        'Buy': '👍 Recommended',
        'Hold': '⏸️ Neutral',
        'Sell': '👎 Not Recommended',
        'Strong Sell': '🔴 Strongly Not Recommended'
    };
    return descriptions[rating] || 'Analysis';
}

/**
 * Format large numbers
 */
function formatNumber(num) {
    if (num >= 1e9) return (num / 1e9).toFixed(2) + 'B';
    if (num >= 1e6) return (num / 1e6).toFixed(2) + 'M';
    if (num >= 1e3) return (num / 1e3).toFixed(2) + 'K';
    return num.toLocaleString();
}

/**
 * Show error message
 */
function showError(message) {
    errorMessage.textContent = message;
    errorMessage.classList.remove('hidden');
}

/**
 * Clear error message
 */
function clearError() {
    errorMessage.classList.add('hidden');
}

// Initialize
console.log('Stock Analysis Dashboard Loaded');
