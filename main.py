"""
Ana Uygulama - Finansal Sinyal Sistemi
"""

import sys
import json
from datetime import datetime
from data_collector import DataCollector
from signal_generator import SignalGenerator, format_signal_for_whatsapp
from backtest import Backtester
import config

def collect_data():
    """Veri topla"""
    print("\n" + "="*60)
    print("📡 VERİ TOPLAMA")
    print("="*60)
    
    collector = DataCollector()
    data = collector.fetch_all_data()
    
    return data

def generate_signals(data):
    """Sinyal üret"""
    print("\n" + "="*60)
    print("🎯 SİNYAL ÜRETİMİ")
    print("="*60)
    
    generator = SignalGenerator()
    signals = generator.generate_all_signals(data)
    
    # En iyi sinyalleri göster
    print("\n📋 EN İYİ SİNYALLER:")
    print("-" * 60)
    
    buy_signals = [s for s in signals if s['signal'] == 'BUY'][:10]
    sell_signals = [s for s in signals if s['signal'] == 'SELL'][:5]
    
    print("\n🟢 AL SİNYALLERİ:")
    for i, signal in enumerate(buy_signals, 1):
        print(f"\n{i}. {signal['symbol']} - Skor: {signal['score']}/100")
        print(f"   Fiyat: {signal['price']}")
        print(f"   Stop-Loss: {signal['risk_metrics']['stop_loss']}")
        print(f"   Take-Profit: {signal['risk_metrics']['take_profit']}")
        print(f"   Sebepler:")
        for reason in signal['reasons'][:3]:
            print(f"     • {reason}")
    
    if sell_signals:
        print("\n🔴 SAT SİNYALLERİ:")
        for i, signal in enumerate(sell_signals, 1):
            print(f"\n{i}. {signal['symbol']} - Skor: {signal['score']}/100")
            print(f"   Fiyat: {signal['price']}")
    
    return signals

def run_backtest(data):
    """Backtest çalıştır"""
    print("\n" + "="*60)
    print("🔙 BACKTEST")
    print("="*60)
    
    backtester = Backtester(initial_capital=config.INITIAL_CAPITAL)
    results = backtester.run_backtest(data)
    
    if results:
        backtester.print_results(results)
        return results
    else:
        print("❌ Backtest sonuçları hesaplanamadı")
        return None

def save_signals_to_file(signals, filename='data/signals.json'):
    """Sinyalleri dosyaya kaydet"""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(signals, f, indent=2, ensure_ascii=False)
        print(f"\n💾 Sinyaller kaydedildi: {filename}")
    except Exception as e:
        print(f"❌ Sinyaller kaydedilemedi: {e}")

def generate_whatsapp_report(signals):
    """WhatsApp için özet rapor oluştur"""
    buy_signals = [s for s in signals if s['signal'] == 'BUY'][:5]
    
    if not buy_signals:
        return "ℹ️ Şu anda aktif AL sinyali bulunmuyor."
    
    report = f"📊 *FİNANSAL SİNYAL RAPORU*\n"
    report += f"🕐 {datetime.now().strftime('%d.%m.%Y %H:%M')}\n\n"
    report += f"🟢 *EN İYİ {len(buy_signals)} AL SİNYALİ:*\n\n"
    
    for i, signal in enumerate(buy_signals, 1):
        report += f"{i}. *{signal['symbol']}*\n"
        report += f"   💰 {signal['price']} | 📊 {signal['score']}/100\n"
        report += f"   🛑 SL: {signal['risk_metrics']['stop_loss']}\n"
        report += f"   🎯 TP: {signal['risk_metrics']['take_profit']}\n\n"
    
    report += "⚠️ *Bu bir yatırım tavsiyesi değildir. Kendi araştırmanızı yapın.*"
    
    return report

def main():
    """Ana fonksiyon"""
    print("\n" + "="*70)
    print("💼 FİNANSAL SİNYAL SİSTEMİ")
    print("="*70)
    print(f"🕐 {datetime.now().strftime('%d %B %Y, %H:%M:%S')}")
    
    # 1. Veri topla
    data = collect_data()
    
    if not data:
        print("\n❌ Veri toplanamadı. Çıkılıyor...")
        return
    
    # 2. Sinyal üret
    signals = generate_signals(data)
    
    # 3. Sinyalleri kaydet
    save_signals_to_file(signals)
    
    # 4. WhatsApp raporu
    whatsapp_report = generate_whatsapp_report(signals)
    print("\n" + "="*60)
    print("📱 WHATSAPP RAPORU")
    print("="*60)
    print(whatsapp_report)
    
    # WhatsApp raporu dosyaya kaydet
    with open('data/whatsapp_report.txt', 'w', encoding='utf-8') as f:
        f.write(whatsapp_report)
    
    # 5. Backtest (isteğe bağlı)
    run_backtest_option = input("\n\n🔙 Backtest çalıştırmak ister misin? (e/h): ").lower()
    
    if run_backtest_option == 'e':
        backtest_results = run_backtest(data)
        
        if backtest_results:
            # Backtest sonuçlarını kaydet
            with open('data/backtest_results.json', 'w') as f:
                # Portfolio history çok büyük olabilir, sadece özet kaydet
                summary = {k: v for k, v in backtest_results.items() if k != 'portfolio_history'}
                json.dump(summary, f, indent=2)
    
    print("\n" + "="*70)
    print("✅ İşlem tamamlandı!")
    print("="*70)

if __name__ == "__main__":
    main()
