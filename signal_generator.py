"""
Sinyal Üretim Motoru
AL/SAT sinyalleri üretir ve skorlar
"""

import pandas as pd
import numpy as np
from datetime import datetime
import config
from technical_analysis import TechnicalAnalyzer

class SignalGenerator:
    def __init__(self):
        self.min_score = config.MIN_SIGNAL_SCORE
        
    def generate_signal(self, symbol, data, indicators):
        """
        Bir sembol için AL/SAT sinyali üret
        
        Returns:
            dict: {
                'symbol': str,
                'signal': 'BUY'|'SELL'|'HOLD',
                'score': float (0-100),
                'price': float,
                'reasons': list of str,
                'risk_metrics': dict
            }
        """
        
        score = 0
        reasons = []
        signal_type = 'HOLD'
        
        current_price = indicators['Close']
        
        # 1. RSI Analizi (15 puan)
        rsi = indicators['RSI']
        if rsi < config.RSI_OVERSOLD:
            score += 15
            reasons.append(f"🟢 RSI aşırı satım: {rsi:.1f}")
        elif rsi > config.RSI_OVERBOUGHT:
            score -= 15
            reasons.append(f"🔴 RSI aşırı alım: {rsi:.1f}")
        elif 40 <= rsi <= 60:
            score += 5
            reasons.append(f"🟡 RSI nötr: {rsi:.1f}")
        
        # 2. MACD Analizi (20 puan)
        macd_diff = indicators['MACD_Diff']
        if macd_diff > 0:
            score += 20
            reasons.append(f"🟢 MACD pozitif kesişim")
        elif macd_diff < 0:
            score -= 20
            reasons.append(f"🔴 MACD negatif kesişim")
        
        # 3. Bollinger Bands (15 puan)
        bb_position = indicators['BB_Position']
        if bb_position < 0.2:
            score += 15
            reasons.append(f"🟢 Alt Bollinger'a yakın")
        elif bb_position > 0.8:
            score -= 15
            reasons.append(f"🔴 Üst Bollinger'a yakın")
        
        # 4. Hareketli Ortalama Trendi (20 puan)
        sma_20 = indicators['SMA_20']
        sma_50 = indicators['SMA_50']
        
        if current_price > sma_20 > sma_50:
            score += 20
            reasons.append(f"🟢 Güçlü yükseliş trendi (SMA20 > SMA50)")
        elif current_price < sma_20 < sma_50:
            score -= 20
            reasons.append(f"🔴 Güçlü düşüş trendi (SMA20 < SMA50)")
        elif current_price > sma_20:
            score += 10
            reasons.append(f"🟡 Fiyat SMA20 üzerinde")
        
        # 5. Hacim Analizi (15 puan)
        volume_ratio = indicators['Volume_Ratio']
        if volume_ratio > config.VOLUME_SPIKE_THRESHOLD:
            score += 15
            reasons.append(f"🟢 Yüksek hacim: {volume_ratio:.2f}x")
        elif volume_ratio < 0.7:
            score -= 5
            reasons.append(f"🟡 Düşük hacim: {volume_ratio:.2f}x")
        
        # 6. Momentum (ROC) (10 puan)
        roc = indicators['ROC']
        if roc > 5:
            score += 10
            reasons.append(f"🟢 Pozitif momentum: {roc:.1f}%")
        elif roc < -5:
            score -= 10
            reasons.append(f"🔴 Negatif momentum: {roc:.1f}%")
        
        # 7. Stochastic (5 puan)
        stoch_k = indicators['Stoch_K']
        if stoch_k < 20:
            score += 5
            reasons.append(f"🟢 Stochastic aşırı satım")
        elif stoch_k > 80:
            score -= 5
            reasons.append(f"🔴 Stochastic aşırı alım")
        
        # Skoru 0-100 arasına normalize et
        normalized_score = max(0, min(100, 50 + score))
        
        # Sinyal Tipi Belirle
        if normalized_score >= 70:
            signal_type = 'BUY'
        elif normalized_score <= 30:
            signal_type = 'SELL'
        else:
            signal_type = 'HOLD'
        
        # Risk Metrikleri
        risk_metrics = self.calculate_risk_metrics(current_price, indicators)
        
        return {
            'symbol': symbol,
            'signal': signal_type,
            'score': round(normalized_score, 1),
            'price': round(current_price, 2),
            'timestamp': datetime.now().isoformat(),
            'reasons': reasons,
            'risk_metrics': risk_metrics,
            'indicators': {
                'RSI': round(rsi, 1),
                'MACD_Diff': round(macd_diff, 4),
                'BB_Position': round(bb_position, 2),
                'Volume_Ratio': round(volume_ratio, 2),
                'ROC': round(roc, 2)
            }
        }
    
    def calculate_risk_metrics(self, current_price, indicators):
        """
        Risk yönetimi metrikleri hesapla
        """
        stop_loss = current_price * (1 - config.STOP_LOSS_PERCENT / 100)
        take_profit = current_price * (1 + config.TAKE_PROFIT_PERCENT / 100)
        
        support = indicators['Support']
        resistance = indicators['Resistance']
        
        # Risk/Reward oranı
        risk = current_price - support if support > 0 else current_price * 0.05
        reward = resistance - current_price if resistance > 0 else current_price * 0.15
        risk_reward_ratio = reward / risk if risk > 0 else 0
        
        return {
            'stop_loss': round(stop_loss, 2),
            'take_profit': round(take_profit, 2),
            'support': round(support, 2),
            'resistance': round(resistance, 2),
            'risk_reward_ratio': round(risk_reward_ratio, 2),
            'position_size_percent': config.MAX_POSITION_SIZE
        }
    
    def generate_all_signals(self, data_dict):
        """
        Tüm semboller için sinyal üret
        
        Args:
            data_dict: {symbol: DataFrame}
        
        Returns:
            list of signals sorted by score
        """
        signals = []
        
        print("\n🎯 Sinyaller üretiliyor...")
        
        for symbol, data in data_dict.items():
            try:
                # Teknik analiz
                analyzer = TechnicalAnalyzer(data)
                analyzed_data = analyzer.calculate_all()
                indicators = analyzer.get_latest_indicators()
                
                # Sinyal üret
                signal = self.generate_signal(symbol, analyzed_data, indicators)
                
                # Sadece güçlü sinyalleri al
                if signal['signal'] in ['BUY', 'SELL']:
                    signals.append(signal)
                    print(f"✅ {symbol}: {signal['signal']} (Skor: {signal['score']})")
                
            except Exception as e:
                print(f"❌ {symbol} sinyal hatası: {e}")
        
        # Skora göre sırala
        signals.sort(key=lambda x: x['score'], reverse=True)
        
        print(f"\n✅ {len(signals)} sinyal üretildi")
        return signals
    
    def filter_signals(self, signals, signal_type=None, min_score=None):
        """
        Sinyalleri filtrele
        """
        filtered = signals
        
        if signal_type:
            filtered = [s for s in filtered if s['signal'] == signal_type]
        
        if min_score:
            filtered = [s for s in filtered if s['score'] >= min_score]
        
        return filtered

def format_signal_for_whatsapp(signal):
    """
    WhatsApp için sinyal formatla
    """
    emoji = "🟢" if signal['signal'] == 'BUY' else "🔴"
    
    msg = f"{emoji} *{signal['signal']}* - {signal['symbol']}\n"
    msg += f"💰 Fiyat: {signal['price']}\n"
    msg += f"📊 Skor: {signal['score']}/100\n\n"
    
    msg += "*Teknik Göstergeler:*\n"
    for key, val in signal['indicators'].items():
        msg += f"  • {key}: {val}\n"
    
    msg += f"\n*Risk Yönetimi:*\n"
    rm = signal['risk_metrics']
    msg += f"  🛑 Stop-Loss: {rm['stop_loss']}\n"
    msg += f"  🎯 Take-Profit: {rm['take_profit']}\n"
    msg += f"  📉 Destek: {rm['support']}\n"
    msg += f"  📈 Direnç: {rm['resistance']}\n"
    msg += f"  ⚖️ Risk/Reward: {rm['risk_reward_ratio']}\n"
    
    msg += f"\n*Sebepler:*\n"
    for reason in signal['reasons'][:5]:  # İlk 5 sebep
        msg += f"  {reason}\n"
    
    return msg
