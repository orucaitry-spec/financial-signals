"""
Veri Toplama Modülü
Yahoo Finance API kullanarak finansal veri çeker
"""

import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import config
import json

class DataCollector:
    def __init__(self):
        self.symbols = config.ALL_SYMBOLS
        
    def fetch_data(self, symbol, period=config.DATA_PERIOD, interval=config.DATA_INTERVAL):
        """
        Belirli bir sembol için veri çeker
        """
        try:
            ticker = yf.Ticker(symbol)
            data = ticker.history(period=period, interval=interval)
            
            if data.empty:
                print(f"❌ {symbol}: Veri bulunamadı")
                return None
                
            # Temel bilgileri ekle
            info = ticker.info
            data['Symbol'] = symbol
            
            return data
            
        except Exception as e:
            print(f"❌ {symbol} için hata: {e}")
            return None
    
    def fetch_all_data(self):
        """
        Tüm semboller için veri çeker
        """
        all_data = {}
        
        print("📊 Veri toplama başlıyor...")
        
        for symbol in self.symbols:
            print(f"⏳ {symbol} çekiliyor...")
            data = self.fetch_data(symbol)
            
            if data is not None:
                all_data[symbol] = data
                print(f"✅ {symbol}: {len(data)} gün veri alındı")
            else:
                print(f"⚠️ {symbol}: Atlandı")
        
        print(f"\n✅ Toplam {len(all_data)}/{len(self.symbols)} sembol için veri toplandı")
        return all_data
    
    def get_latest_price(self, symbol):
        """
        Son fiyatı döndürür
        """
        try:
            ticker = yf.Ticker(symbol)
            data = ticker.history(period='1d')
            if not data.empty:
                return data['Close'].iloc[-1]
            return None
        except:
            return None
    
    def get_info(self, symbol):
        """
        Sembol hakkında genel bilgi
        """
        try:
            ticker = yf.Ticker(symbol)
            info = ticker.info
            return {
                'name': info.get('longName', symbol),
                'sector': info.get('sector', 'N/A'),
                'market_cap': info.get('marketCap', 'N/A'),
                'currency': info.get('currency', 'USD')
            }
        except:
            return {'name': symbol, 'sector': 'N/A', 'market_cap': 'N/A', 'currency': 'N/A'}
    
    def save_data(self, data_dict, filename='data/market_data.json'):
        """
        Veriyi JSON formatında kaydeder
        """
        try:
            # DataFrame'leri serialize edilebilir formata çevir
            serializable_data = {}
            for symbol, df in data_dict.items():
                serializable_data[symbol] = {
                    'data': df.to_dict(orient='records'),
                    'columns': list(df.columns),
                    'last_updated': datetime.now().isoformat()
                }
            
            with open(filename, 'w') as f:
                json.dump(serializable_data, f, indent=2)
            
            print(f"💾 Veri kaydedildi: {filename}")
            return True
        except Exception as e:
            print(f"❌ Veri kaydedilemedi: {e}")
            return False

if __name__ == "__main__":
    collector = DataCollector()
    data = collector.fetch_all_data()
    
    # Örnek: İlk 3 sembolün son 5 gününü göster
    for symbol in list(data.keys())[:3]:
        print(f"\n{symbol} Son 5 Gün:")
        print(data[symbol][['Close', 'Volume']].tail())
