import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class TechnicalAnalysis:
    """Performs technical analysis on stock data (FREE open-source)"""
    
    def __init__(self, daily_data):
        """
        Initialize with daily stock data
        daily_data: list of dicts with 'date', 'open', 'high', 'low', 'close', 'volume'
        """
        self.df = pd.DataFrame(daily_data)
        self.df['date'] = pd.to_datetime(self.df['date'])
        self.df = self.df.sort_values('date').reset_index(drop=True)
    
    def calculate_moving_averages(self, short_period=20, long_period=50):
        """
        Calculate short-term and long-term moving averages
        """
        self.df[f'SMA_{short_period}'] = self.df['close'].rolling(window=short_period).mean()
        self.df[f'SMA_{long_period}'] = self.df['close'].rolling(window=long_period).mean()
        
        current_price = self.df['close'].iloc[-1]
        sma_short = self.df[f'SMA_{short_period}'].iloc[-1]
        sma_long = self.df[f'SMA_{long_period}'].iloc[-1]
        
        return {
            'current_price': round(current_price, 2),
            f'sma_{short_period}': round(sma_short, 2) if not pd.isna(sma_short) else None,
            f'sma_{long_period}': round(sma_long, 2) if not pd.isna(sma_long) else None,
            'signal': 'bullish' if sma_short > sma_long else 'bearish' if sma_short < sma_long else 'neutral'
        }
    
    def calculate_rsi(self, period=14):
        """
        Calculate Relative Strength Index (RSI)
        RSI > 70: Overbought (potential sell signal)
        RSI < 30: Oversold (potential buy signal)
        """
        delta = self.df['close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        
        current_rsi = rsi.iloc[-1]
        
        if current_rsi > 70:
            signal = 'overbought'
        elif current_rsi < 30:
            signal = 'oversold'
        else:
            signal = 'normal'
        
        return {
            'rsi': round(current_rsi, 2) if not pd.isna(current_rsi) else None,
            'signal': signal,
            'interpretation': 'Potential sell pressure' if current_rsi > 70 else 'Potential buy opportunity' if current_rsi < 30 else 'Neutral zone'
        }
    
    def calculate_macd(self):
        """
        Calculate MACD (Moving Average Convergence Divergence)
        """
        ema_12 = self.df['close'].ewm(span=12).mean()
        ema_26 = self.df['close'].ewm(span=26).mean()
        
        macd_line = ema_12 - ema_26
        signal_line = macd_line.ewm(span=9).mean()
        histogram = macd_line - signal_line
        
        current_macd = macd_line.iloc[-1]
        current_signal = signal_line.iloc[-1]
        current_histogram = histogram.iloc[-1]
        
        if current_macd > current_signal and current_histogram > 0:
            signal = 'bullish'
        elif current_macd < current_signal and current_histogram < 0:
            signal = 'bearish'
        else:
            signal = 'neutral'
        
        return {
            'macd': round(current_macd, 4) if not pd.isna(current_macd) else None,
            'signal_line': round(current_signal, 4) if not pd.isna(current_signal) else None,
            'histogram': round(current_histogram, 4) if not pd.isna(current_histogram) else None,
            'signal': signal
        }
    
    def calculate_bollinger_bands(self, period=20, std_dev=2):
        """
        Calculate Bollinger Bands
        """
        sma = self.df['close'].rolling(window=period).mean()
        std = self.df['close'].rolling(window=period).std()
        
        upper_band = sma + (std * std_dev)
        lower_band = sma - (std * std_dev)
        middle_band = sma
        
        current_price = self.df['close'].iloc[-1]
        current_upper = upper_band.iloc[-1]
        current_lower = lower_band.iloc[-1]
        current_middle = middle_band.iloc[-1]
        
        if current_price > current_upper:
            signal = 'overbought'
        elif current_price < current_lower:
            signal = 'oversold'
        else:
            signal = 'neutral'
        
        return {
            'current_price': round(current_price, 2),
            'upper_band': round(current_upper, 2) if not pd.isna(current_upper) else None,
            'middle_band': round(current_middle, 2) if not pd.isna(current_middle) else None,
            'lower_band': round(current_lower, 2) if not pd.isna(current_lower) else None,
            'signal': signal
        }
    
    def calculate_price_momentum(self, period=10):
        """
        Calculate price momentum over a period
        """
        if len(self.df) < period:
            return {'momentum': 0, 'trend': 'insufficient_data'}
        
        current_price = self.df['close'].iloc[-1]
        previous_price = self.df['close'].iloc[-period]
        
        momentum = ((current_price - previous_price) / previous_price) * 100
        
        if momentum > 2:
            trend = 'strong_uptrend'
        elif momentum > 0:
            trend = 'uptrend'
        elif momentum < -2:
            trend = 'strong_downtrend'
        elif momentum < 0:
            trend = 'downtrend'
        else:
            trend = 'neutral'
        
        return {
            'momentum_pct': round(momentum, 2),
            'trend': trend,
            'current_price': round(current_price, 2),
            'price_period_ago': round(previous_price, 2)
        }
    
    def get_all_indicators(self):
        """
        Calculate all technical indicators
        """
        return {
            'moving_averages': self.calculate_moving_averages(),
            'rsi': self.calculate_rsi(),
            'macd': self.calculate_macd(),
            'bollinger_bands': self.calculate_bollinger_bands(),
            'momentum': self.calculate_price_momentum()
        }
