"""
Test Script - Sistem Testi
Basit bir test çalıştırır (gerçek veriler yerine demo)
"""

import sys
from datetime import datetime

def test_imports():
    """Modül importlarını test et"""
    print("📦 Modül importları test ediliyor...")
    try:
        import config
        from data_collector import DataCollector
        from technical_analysis import TechnicalAnalyzer
        from signal_generator import SignalGenerator
        from backtest import Backtester
        print("✅ Tüm modüller başarıyla import edildi")
        return True
    except Exception as e:
        print(f"❌ Import hatası: {e}")
        return False

def test_config():
    """Konfigürasyonu test et"""
    print("\n⚙️ Konfigürasyon test ediliyor...")
    try:
        import config
        print(f"  • BIST Sembolleri: {len(config.BIST_SYMBOLS)} adet")
        print(f"  • Kripto: {len(config.CRYPTO_SYMBOLS)} adet")
        print(f"  • Metal: {len(config.METAL_SYMBOLS)} adet")
        print(f"  • Toplam: {len(config.ALL_SYMBOLS)} adet")
        print(f"  • Min Sinyal Skoru: {config.MIN_SIGNAL_SCORE}")
        print("✅ Konfigürasyon geçerli")
        return True
    except Exception as e:
        print(f"❌ Konfigürasyon hatası: {e}")
        return False

def test_data_collector():
    """Veri toplama test (sadece 1 sembol)"""
    print("\n📊 Veri toplama test ediliyor...")
    try:
        from data_collector import DataCollector
        collector = DataCollector()
        
        # Sadece 1 sembol test et
        test_symbol = 'BTC-USD'
        print(f"  • {test_symbol} çekiliyor...")
        data = collector.fetch_data(test_symbol, period='1mo')
        
        if data is not None and not data.empty:
            print(f"  • Başarılı! {len(data)} gün veri alındı")
            print(f"  • Son fiyat: {data['Close'].iloc[-1]:.2f}")
            print("✅ Veri toplama çalışıyor")
            return True
        else:
            print("❌ Veri alınamadı")
            return False
    except Exception as e:
        print(f"❌ Veri toplama hatası: {e}")
        return False

def test_technical_analysis():
    """Teknik analiz test"""
    print("\n📈 Teknik analiz test ediliyor...")
    try:
        from data_collector import DataCollector
        from technical_analysis import TechnicalAnalyzer
        
        collector = DataCollector()
        data = collector.fetch_data('BTC-USD', period='3mo')
        
        if data is None or data.empty:
            print("❌ Test verisi alınamadı")
            return False
        
        analyzer = TechnicalAnalyzer(data)
        analyzed = analyzer.calculate_all()
        indicators = analyzer.get_latest_indicators()
        
        print(f"  • RSI: {indicators['RSI']:.2f}")
        print(f"  • MACD Diff: {indicators['MACD_Diff']:.4f}")
        print(f"  • Volume Ratio: {indicators['Volume_Ratio']:.2f}")
        print("✅ Teknik analiz çalışıyor")
        return True
    except Exception as e:
        print(f"❌ Teknik analiz hatası: {e}")
        return False

def test_signal_generation():
    """Sinyal üretimi test"""
    print("\n🎯 Sinyal üretimi test ediliyor...")
    try:
        from data_collector import DataCollector
        from signal_generator import SignalGenerator
        
        collector = DataCollector()
        
        # 3 sembol test et
        test_symbols = ['BTC-USD', 'ETH-USD', 'GARAN.IS']
        test_data = {}
        
        for symbol in test_symbols:
            data = collector.fetch_data(symbol, period='3mo')
            if data is not None and not data.empty:
                test_data[symbol] = data
        
        if not test_data:
            print("❌ Test verisi alınamadı")
            return False
        
        generator = SignalGenerator()
        signals = generator.generate_all_signals(test_data)
        
        print(f"  • {len(signals)} sinyal üretildi")
        
        if signals:
            best = signals[0]
            print(f"  • En iyi sinyal: {best['symbol']} ({best['signal']}) - Skor: {best['score']}")
        
        print("✅ Sinyal üretimi çalışıyor")
        return True
    except Exception as e:
        print(f"❌ Sinyal üretimi hatası: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Ana test fonksiyonu"""
    print("\n" + "="*60)
    print("🧪 FİNANSAL SİNYAL SİSTEMİ - TEST PAKETİ")
    print("="*60)
    print(f"🕐 {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}\n")
    
    results = []
    
    # Test paketini çalıştır
    results.append(("Import Test", test_imports()))
    results.append(("Konfigürasyon Test", test_config()))
    results.append(("Veri Toplama Test", test_data_collector()))
    results.append(("Teknik Analiz Test", test_technical_analysis()))
    results.append(("Sinyal Üretimi Test", test_signal_generation()))
    
    # Sonuçları özetle
    print("\n" + "="*60)
    print("📋 TEST SONUÇLARI")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ BAŞARILI" if result else "❌ BAŞARISIZ"
        print(f"{test_name}: {status}")
    
    print(f"\nToplam: {passed}/{total} test başarılı")
    
    if passed == total:
        print("\n🎉 Tüm testler başarılı! Sistem çalışır durumda.")
        return 0
    else:
        print("\n⚠️ Bazı testler başarısız. Lütfen hataları kontrol edin.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
