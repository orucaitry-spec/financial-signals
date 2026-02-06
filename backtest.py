"""
Backtest Modülü
Geçmiş verilerde sinyal stratejisini test eder
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import config
from technical_analysis import TechnicalAnalyzer
from signal_generator import SignalGenerator

class Backtester:
    def __init__(self, initial_capital=config.INITIAL_CAPITAL):
        self.initial_capital = initial_capital
        self.capital = initial_capital
        self.positions = {}  # {symbol: {'shares': x, 'entry_price': y, 'entry_date': z}}
        self.trades = []
        self.portfolio_values = []
        
    def run_backtest(self, data_dict, start_date=None, end_date=None):
        """
        Backtest çalıştır
        
        Args:
            data_dict: {symbol: DataFrame with OHLCV}
            start_date: str 'YYYY-MM-DD'
            end_date: str 'YYYY-MM-DD'
        """
        print(f"\n🔙 Backtest başlıyor...")
        print(f"💰 Başlangıç sermayesi: {self.initial_capital:,.0f} TL")
        
        # Tarihleri parse et
        if start_date:
            start = pd.to_datetime(start_date)
        else:
            start = pd.to_datetime(config.BACKTEST_START)
            
        if end_date:
            end = pd.to_datetime(end_date)
        else:
            end = pd.to_datetime(config.BACKTEST_END)
        
        # Tüm sembollerin tarih aralıklarını filtrele
        filtered_data = {}
        for symbol, df in data_dict.items():
            df_filtered = df[(df.index >= start) & (df.index <= end)]
            if len(df_filtered) > 50:  # En az 50 günlük veri olmalı
                filtered_data[symbol] = df_filtered
        
        print(f"📅 Tarih aralığı: {start.date()} - {end.date()}")
        print(f"📊 Test edilecek sembol sayısı: {len(filtered_data)}")
        
        # Her gün için simülasyon
        all_dates = pd.date_range(start, end, freq='D')
        
        for current_date in all_dates:
            # Sadece işlem günleri
            if current_date.weekday() >= 5:  # Cumartesi-Pazar
                continue
            
            # Bu gün için sinyalleri üret
            daily_signals = self._generate_signals_for_date(filtered_data, current_date)
            
            # Pozisyon yönetimi
            self._manage_positions(current_date, filtered_data)
            
            # Yeni pozisyonlar aç
            self._open_positions(daily_signals, current_date)
            
            # Portföy değerini kaydet
            portfolio_value = self._calculate_portfolio_value(current_date, filtered_data)
            self.portfolio_values.append({
                'date': current_date,
                'value': portfolio_value,
                'cash': self.capital,
                'positions': len(self.positions)
            })
        
        # Sonuçları hesapla
        results = self._calculate_results()
        
        return results
    
    def _generate_signals_for_date(self, data_dict, date):
        """Belirli bir tarih için sinyaller üret"""
        signals = []
        generator = SignalGenerator()
        
        for symbol, df in data_dict.items():
            # Bu tarihe kadar olan veriyi al
            historical_data = df[df.index <= date]
            
            if len(historical_data) < 50:
                continue
            
            try:
                # Teknik analiz
                analyzer = TechnicalAnalyzer(historical_data)
                analyzed = analyzer.calculate_all()
                indicators = analyzer.get_latest_indicators()
                
                # Sinyal üret
                signal = generator.generate_signal(symbol, analyzed, indicators)
                
                if signal['signal'] in ['BUY', 'SELL']:
                    signals.append(signal)
            except:
                pass
        
        return signals
    
    def _manage_positions(self, date, data_dict):
        """Mevcut pozisyonları yönet (stop-loss, take-profit)"""
        closed_positions = []
        
        for symbol, position in self.positions.items():
            if symbol not in data_dict:
                continue
            
            df = data_dict[symbol]
            current_data = df[df.index <= date]
            
            if current_data.empty:
                continue
            
            current_price = current_data.iloc[-1]['Close']
            entry_price = position['entry_price']
            shares = position['shares']
            
            # PnL hesapla
            pnl_percent = ((current_price - entry_price) / entry_price) * 100
            
            # Stop-loss veya take-profit kontrolü
            should_close = False
            reason = ""
            
            if pnl_percent <= -config.STOP_LOSS_PERCENT:
                should_close = True
                reason = "Stop-Loss"
            elif pnl_percent >= config.TAKE_PROFIT_PERCENT:
                should_close = True
                reason = "Take-Profit"
            
            if should_close:
                # Pozisyonu kapat
                exit_value = shares * current_price
                self.capital += exit_value
                
                self.trades.append({
                    'symbol': symbol,
                    'type': 'SELL',
                    'entry_date': position['entry_date'],
                    'exit_date': date,
                    'entry_price': entry_price,
                    'exit_price': current_price,
                    'shares': shares,
                    'pnl': exit_value - (shares * entry_price),
                    'pnl_percent': pnl_percent,
                    'reason': reason
                })
                
                closed_positions.append(symbol)
        
        # Kapatılan pozisyonları kaldır
        for symbol in closed_positions:
            del self.positions[symbol]
    
    def _open_positions(self, signals, date):
        """Yeni pozisyonlar aç"""
        # Sadece BUY sinyalleri
        buy_signals = [s for s in signals if s['signal'] == 'BUY']
        buy_signals.sort(key=lambda x: x['score'], reverse=True)
        
        # Maksimum 5 pozisyon aynı anda açık olabilir
        max_positions = 5
        
        for signal in buy_signals:
            if len(self.positions) >= max_positions:
                break
            
            symbol = signal['symbol']
            
            # Zaten pozisyon varsa geç
            if symbol in self.positions:
                continue
            
            # Pozisyon büyüklüğü hesapla
            position_size = (self.capital * config.MAX_POSITION_SIZE / 100)
            
            if position_size < 1000:  # Minimum 1000 TL
                continue
            
            price = signal['price']
            shares = position_size / price
            
            # Pozisyonu aç
            self.positions[symbol] = {
                'shares': shares,
                'entry_price': price,
                'entry_date': date,
                'signal_score': signal['score']
            }
            
            self.capital -= position_size
            
            self.trades.append({
                'symbol': symbol,
                'type': 'BUY',
                'entry_date': date,
                'entry_price': price,
                'shares': shares,
                'cost': position_size,
                'signal_score': signal['score']
            })
    
    def _calculate_portfolio_value(self, date, data_dict):
        """Toplam portföy değerini hesapla"""
        total = self.capital
        
        for symbol, position in self.positions.items():
            if symbol not in data_dict:
                continue
            
            df = data_dict[symbol]
            current_data = df[df.index <= date]
            
            if not current_data.empty:
                current_price = current_data.iloc[-1]['Close']
                total += position['shares'] * current_price
        
        return total
    
    def _calculate_results(self):
        """Backtest sonuçlarını hesapla"""
        if not self.portfolio_values:
            return None
        
        final_value = self.portfolio_values[-1]['value']
        total_return = ((final_value - self.initial_capital) / self.initial_capital) * 100
        
        # İşlem analizi
        completed_trades = [t for t in self.trades if 'pnl' in t]
        winning_trades = [t for t in completed_trades if t['pnl'] > 0]
        losing_trades = [t for t in completed_trades if t['pnl'] <= 0]
        
        win_rate = (len(winning_trades) / len(completed_trades) * 100) if completed_trades else 0
        
        avg_win = np.mean([t['pnl_percent'] for t in winning_trades]) if winning_trades else 0
        avg_loss = np.mean([t['pnl_percent'] for t in losing_trades]) if losing_trades else 0
        
        # Maksimum drawdown
        values = [pv['value'] for pv in self.portfolio_values]
        peak = values[0]
        max_drawdown = 0
        
        for val in values:
            if val > peak:
                peak = val
            drawdown = ((peak - val) / peak) * 100
            if drawdown > max_drawdown:
                max_drawdown = drawdown
        
        return {
            'initial_capital': self.initial_capital,
            'final_value': final_value,
            'total_return_percent': round(total_return, 2),
            'total_trades': len(completed_trades),
            'winning_trades': len(winning_trades),
            'losing_trades': len(losing_trades),
            'win_rate_percent': round(win_rate, 2),
            'avg_win_percent': round(avg_win, 2),
            'avg_loss_percent': round(avg_loss, 2),
            'max_drawdown_percent': round(max_drawdown, 2),
            'total_profit': final_value - self.initial_capital,
            'portfolio_history': self.portfolio_values,
            'trades': completed_trades
        }
    
    def print_results(self, results):
        """Sonuçları yazdır"""
        print("\n" + "="*60)
        print("📊 BACKTEST SONUÇLARI")
        print("="*60)
        print(f"\n💰 Sermaye:")
        print(f"   Başlangıç: {results['initial_capital']:,.0f} TL")
        print(f"   Bitiş:     {results['final_value']:,.0f} TL")
        print(f"   Kazanç:    {results['total_profit']:,.0f} TL ({results['total_return_percent']:+.2f}%)")
        
        print(f"\n📈 İşlemler:")
        print(f"   Toplam:    {results['total_trades']}")
        print(f"   Kazanan:   {results['winning_trades']} (Ort: {results['avg_win_percent']:+.2f}%)")
        print(f"   Kaybeden:  {results['losing_trades']} (Ort: {results['avg_loss_percent']:+.2f}%)")
        print(f"   Başarı:    %{results['win_rate_percent']}")
        
        print(f"\n📉 Risk:")
        print(f"   Max Drawdown: %{results['max_drawdown_percent']}")
        
        print("\n" + "="*60)
