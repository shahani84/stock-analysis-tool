class FundamentalAnalysis:
    """Analyzes fundamental financial metrics (FREE data from yfinance)"""
    
    def __init__(self, company_overview):
        """
        Initialize with company overview data
        """
        self.company = company_overview
    
    def parse_value(self, value):
        """
        Parse string value to float, handling 'N/A' and percentages
        """
        if value == 'N/A' or value is None:
            return None
        
        try:
            if isinstance(value, str):
                # Handle percentages
                if '%' in value:
                    return float(value.replace('%', ''))
                # Handle large numbers with B, M, K
                if 'B' in value:
                    return float(value.replace('B', '')) * 1e9
                if 'M' in value:
                    return float(value.replace('M', '')) * 1e6
                if 'K' in value:
                    return float(value.replace('K', '')) * 1e3
                return float(value)
            return float(value)
        except:
            return None
    
    def analyze_valuation(self):
        """
        Analyze valuation metrics (P/E ratio, dividend yield, etc.)
        """
        pe_ratio = self.parse_value(self.company.get('pe_ratio', 'N/A'))
        eps = self.parse_value(self.company.get('eps', 'N/A'))
        dividend_yield = self.parse_value(self.company.get('dividend_yield', 'N/A'))
        
        # Valuation assessment
        pe_assessment = 'N/A'
        if pe_ratio:
            if pe_ratio < 15:
                pe_assessment = 'undervalued'
            elif pe_ratio < 25:
                pe_assessment = 'fairly_valued'
            else:
                pe_assessment = 'overvalued'
        
        return {
            'pe_ratio': pe_ratio,
            'pe_assessment': pe_assessment,
            'eps': eps,
            'dividend_yield_pct': dividend_yield,
            'market_cap': self.company.get('market_cap', 'N/A'),
            'interpretation': f"P/E ratio of {pe_ratio} suggests the stock is {pe_assessment}" if pe_ratio else "Valuation data not available"
        }
    
    def analyze_growth(self):
        """
        Analyze growth potential based on available metrics
        """
        return {
            'beta': self.company.get('beta', 'N/A'),
            'fifty_two_week_high': self.company.get('fifty_two_week_high', 'N/A'),
            'fifty_two_week_low': self.company.get('fifty_two_week_low', 'N/A'),
            'notes': 'Growth analysis based on 52-week price range and beta volatility'
        }
    
    def analyze_risk(self):
        """
        Analyze risk factors
        """
        beta = self.parse_value(self.company.get('beta', 'N/A'))
        
        # Risk assessment based on beta
        if beta is None:
            risk_level = 'unknown'
        elif beta < 1:
            risk_level = 'low'
        elif beta < 1.5:
            risk_level = 'moderate'
        else:
            risk_level = 'high'
        
        return {
            'beta': beta,
            'risk_level': risk_level,
            'interpretation': f"Beta of {beta} indicates {risk_level} volatility compared to market" if beta else "Risk data not available"
        }
    
    def get_all_analysis(self):
        """
        Get complete fundamental analysis
        """
        return {
            'company_name': self.company.get('name', 'N/A'),
            'sector': self.company.get('sector', 'N/A'),
            'industry': self.company.get('industry', 'N/A'),
            'valuation': self.analyze_valuation(),
            'growth': self.analyze_growth(),
            'risk': self.analyze_risk()
        }
