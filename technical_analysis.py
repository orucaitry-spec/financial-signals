"""
Teknik Analiz Modülü
RSI, MACD, Bollinger Bands, Momentum göstergeleri
"""

import pandas as pd
import numpy as np
from ta.momentum import RSIIndicator, StochasticOscillator
from ta.trend import MACD, SMAIndicator, EMAIndicator
from ta.volatility import BollingerBands
from ta.volume import VolumeWeightedAveragePrice
import config

class TechnicalAnalyzer:
    def __init__(self, data):
        """
        data: pandas DataFrame (OHLCV)
        """
        self.data = data.copy()
        self.signals = {}
        
    def calculate_rsi(self):
        """RSI Hesapla"""
        rsi = RSIIndicator(close=self.data['Close'], window=config.RSI_PERIOD)
        self.data['RSI'] = rsi.rsi()
        
    def calculate_macd(self):
        """MACD Hesapla"""
        macd = MACD(
            close=self.data['Close'],
            window_slow=config.MACD_SLOW,
            window_fast=config.MACD_FAST,
            window_sign=config.MACD_SIGNAL
        )
        self.data['MACD'] = macd.macd()
        self.data['MACD_Signal'] = macd.macd_signal()
        self.data['MACD_Diff'] = macd.macd_diff()
        
    def calculate_bollinger(self):
        """Bollinger Bands Hesapla"""
        bollinger = BollingerBands(
            close=self.data['Close'],
            window=config.BOLLINGER_PERIOD,
            window_dev=config.BOLLINGER_STD
        )
        self.data['BB_High'] = bollinger.bollinger_hband()
        self.data['BB_Mid'] = bollinger.bollinger_mavg()
        self.data['BB_Low'] = bollinger.bollinger_lband()
        self.data['BB_Width'] = (self.data['BB_High'] - self.data['BB_Low']) / self.data['BB_Mid']
        
    def calculate_moving_averages(self):
        """Hareketli Ortalamalar"""
        self.data['SMA_20'] = SMAIndicator(close=self.data['Close'], window=config.SMA_SHORT).sma_indicator()
        self.data['SMA_50'] = SMAIndicator(close=self.data['Close'], window=config.SMA_LONG).sma_indicator()
        self.data['EMA_12'] = EMAIndicator(close=self.data['Close'], window=config.EMA_PERIOD).ema_indicator()
        
    def calculate_volume_indicators(self):
        """Hacim İndikatörleri"""
        self.data['Volume_MA'] = self.data['Volume'].rolling(window=config.VOLUME_MA_PERIOD).mean()
        self.data['Volume_Ratio'] = self.data['Volume'] / self.data['Volume_MA']
        
    def calculate_momentum(self):
        """Momentum Göstergeleri"""
        # Rate of Change (ROC)
        self.data['ROC'] = self.data['Close'].pct_change(periods=10) * 100
        
        # Stochastic Oscillator
        stoch = StochasticOscillator(
            high=self.data['High'],
            low=self.data['Low'],
            close=self.data['Close'],
            window=14,
            smooth_window=3
        )
        self.data['Stoch_K'] = stoch.stoch()
        self.data['Stoch_D'] = stoch.stoch_signal()
        
    def calculate_support_resistance(self, window=20):
        """Basit Destek/Direnç Seviyeleri"""
        self.data['Support'] = self.data['Low'].rolling(window=window).min()
        self.data['Resistance'] = self.data['High'].rolling(window=window).max()
        
    def calculate_all(self):
        """Tüm Göstergeleri Hesapla"""
        print("📊 Teknik göstergeler hesaplanıyor...")
        
        self.calculate_rsi()
        self.calculate_macd()
        self.calculate_bollinger()
        self.calculate_moving_averages()
        self.calculate_volume_indicators()
        self.calculate_momentum()
        self.calculate_support_resistance()
        
        print("✅ Teknik analiz tamamlandı")
        return self.data
    
    def get_latest_indicators(self):
        """Son gösterge değerlerini döndür"""
        if self.data.empty:
            return None
            
        latest = self.data.iloc[-1]
        return {
            'Close': latest.get('Close', 0),
            'RSI': latest.get('RSI', 0),
            'MACD': latest.get('MACD', 0),
            'MACD_Signal': latest.get('MACD_Signal', 0),
            'MACD_Diff': latest.get('MACD_Diff', 0),
            'BB_Position': (latest.get('Close', 0) - latest.get('BB_Low', 0)) / (latest.get('BB_High', 0) - latest.get('BB_Low', 0)) if (latest.get('BB_High', 0) - latest.get('BB_Low', 0)) != 0 else 0.5,
            'SMA_20': latest.get('SMA_20', 0),
            'SMA_50': latest.get('SMA_50', 0),
            'Volume_Ratio': latest.get('Volume_Ratio', 1),
            'ROC': latest.get('ROC', 0),
            'Stoch_K': latest.get('Stoch_K', 50),
            'Support': latest.get('Support', 0),
            'Resistance': latest.get('Resistance', 0)
        }

def analyze_symbol(symbol, data):
    """
    Tek bir sembol için analiz yap
    """
    analyzer = TechnicalAnalyzer(data)
    analyzed_data = analyzer.calculate_all()
    indicators = analyzer.get_latest_indicators()
    
    return analyzed_data, indicators
