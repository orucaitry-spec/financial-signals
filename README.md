# Financial Signal System 📊

Oruç için hazırlanmış profesyonel finansal piyasa takip ve AL/SAT sinyal sistemi.

## 🎯 Özellikler

- **50+ Varlık Takibi**: BIST hisseleri, kripto paralar (BTC, ETH, SOL, BNB, AVAX), altın/gümüş
- **Teknik Analiz**: RSI, MACD, Bollinger Bands, hareketli ortalamalar, hacim analizi
- **Otomatik Sinyal Üretimi**: AL/SAT sinyalleri 0-100 skor sistemi ile
- **Risk Yönetimi**: Stop-loss, take-profit, pozisyon büyüklüğü hesaplaması
- **Backtest**: Geçmiş verilerde strateji performansı
- **WhatsApp Entegrasyonu**: Haftalık raporlar ve günlük sinyaller

## 📦 Kurulum

### 1. Bağımlılıkları Yükle

```bash
pip install -r requirements.txt
```

### 2. Veri Klasörü Oluştur

```bash
mkdir data
```

### 3. İlk Çalıştırma

```bash
python main.py
```

## 🚀 Kullanım

### Veri Toplama ve Sinyal Üretimi

```bash
python main.py
```

Bu komut:
1. Yahoo Finance'den güncel verileri çeker
2. Teknik göstergeleri hesaplar
3. AL/SAT sinyalleri üretir
4. WhatsApp raporu oluşturur
5. (İsteğe bağlı) Backtest çalıştırır

### Sadece Veri Toplama

```python
from data_collector import DataCollector

collector = DataCollector()
data = collector.fetch_all_data()
```

### Sadece Sinyal Üretimi

```python
from signal_generator import SignalGenerator

generator = SignalGenerator()
signals = generator.generate_all_signals(data)
```

### Backtest

```python
from backtest import Backtester

backtester = Backtester(initial_capital=100000)
results = backtester.run_backtest(data)
backtester.print_results(results)
```

## 📊 Sinyal Sistemi Metodolojisi

### Puanlama Sistemi (0-100)

Sinyal skoru aşağıdaki göstergelerin ağırlıklı ortalamasıdır:

1. **RSI (15 puan)**: Aşırı alım/satım bölgeleri
2. **MACD (20 puan)**: Trend değişim sinyalleri
3. **Bollinger Bands (15 puan)**: Volatilite ve fiyat pozisyonu
4. **Hareketli Ortalamalar (20 puan)**: Trend yönü (SMA 20/50)
5. **Hacim Analizi (15 puan)**: Alım/satım baskısı
6. **Momentum (10 puan)**: ROC (Rate of Change)
7. **Stochastic (5 puan)**: Aşırı alım/satım teyidi

### Sinyal Tipleri

- **AL (BUY)**: Skor ≥ 70
- **SAT (SELL)**: Skor ≤ 30
- **BEKLE (HOLD)**: 30 < Skor < 70

### Risk Yönetimi

- **Stop-Loss**: %5 (varsayılan)
- **Take-Profit**: %15 (varsayılan)
- **Maksimum Pozisyon**: Portföyün %10'u
- **Destek/Direnç**: 20 günlük min/max seviyeleri

## 🔄 Heartbeat Entegrasyonu

Sistem, OpenClaw heartbeat ile entegre çalışır:

### Pazartesi 09:00 - Haftalık Rapor

```markdown
📊 HAFTALlK FİNANSAL RAPOR

🟢 En İyi 5 AL Sinyali
🔴 Dikkat Edilmesi Gereken SAT Sinyalleri
📈 Geçen Hafta Performans Özeti
```

### Cuma 17:00 - Haftalık Özet

```markdown
📊 HAFTALIK KAPANIŞ ÖZETİ

✅ Gerçekleşen Sinyaller
💰 Kazanç/Kayıp Durumu
📈 Önümüzdeki Hafta Tahminleri
```

### HEARTBEAT.md Yapılandırması

Workspace'deki `HEARTBEAT.md` dosyasına ekle:

```markdown
## Finansal Sinyaller

- **Pazartesi 09:00**: `cd financial-signals && python main.py` çalıştır, WhatsApp raporu oluştur
- **Cuma 17:00**: Haftalık özet ve performans raporu gönder
- **Her Gün 18:00**: Aktif sinyalleri kontrol et
```

## 📱 WhatsApp Bildirimleri

### Sinyal Formatı

```
🟢 AL - GARAN.IS
💰 Fiyat: 25.40
📊 Skor: 85/100

Teknik Göstergeler:
  • RSI: 32.5
  • MACD_Diff: 0.15
  • Volume_Ratio: 2.1x

Risk Yönetimi:
  🛑 Stop-Loss: 24.13
  🎯 Take-Profit: 29.21
  📉 Destek: 23.80
  📈 Direnç: 26.50

Sebepler:
  🟢 RSI aşırı satım: 32.5
  🟢 MACD pozitif kesişim
  🟢 Yüksek hacim: 2.1x
```

## 📁 Dosya Yapısı

```
financial-signals/
├── config.py              # Konfigürasyon ve parametreler
├── data_collector.py      # Yahoo Finance veri çekme
├── technical_analysis.py  # Teknik göstergeler
├── signal_generator.py    # Sinyal üretim motoru
├── backtest.py            # Backtest sistemi
├── main.py                # Ana uygulama
├── requirements.txt       # Python bağımlılıkları
├── README.md              # Bu dosya
├── data/                  # Veri ve sonuçlar
│   ├── signals.json       # Güncel sinyaller
│   ├── backtest_results.json
│   └── whatsapp_report.txt
└── dashboard/             # GitHub Pages (web arayüzü)
    ├── index.html
    ├── style.css
    └── script.js
```

## 🎨 Dashboard (GitHub Pages)

Proje, GitHub Pages üzerinde canlı dashboard içerir:

- Aktif sinyaller
- Performans grafikleri
- Backtest sonuçları
- Günlük güncellenen chart'lar

**URL**: `https://[username].github.io/financial-signals/`

## ⚙️ Konfigürasyon

`config.py` dosyasından parametreleri özelleştirebilirsin:

```python
# Risk Yönetimi
STOP_LOSS_PERCENT = 5.0
TAKE_PROFIT_PERCENT = 15.0
MAX_POSITION_SIZE = 10.0

# Sinyal Eşiği
MIN_SIGNAL_SCORE = 60

# Teknik Göstergeler
RSI_PERIOD = 14
MACD_FAST = 12
MACD_SLOW = 26
```

## 🧪 Backtest Sonuçları

Örnek backtest çıktısı:

```
============================================================
📊 BACKTEST SONUÇLARI
============================================================

💰 Sermaye:
   Başlangıç: 100,000 TL
   Bitiş:     145,230 TL
   Kazanç:    45,230 TL (+45.23%)

📈 İşlemler:
   Toplam:    87
   Kazanan:   58 (Ort: +12.5%)
   Kaybeden:  29 (Ort: -4.2%)
   Başarı:    %66.7

📉 Risk:
   Max Drawdown: %8.3
============================================================
```

## 🔒 Güvenlik ve Sorumluluk Reddi

⚠️ **ÖNEMLİ UYARI**

Bu sistem, eğitim ve araştırma amaçlıdır. Finansal piyasalarda işlem yapmadan önce:

1. **Profesyonel Danışman**: Lisanslı bir finansal danışmana danışın
2. **Risk**: Yatırımlarınız değer kaybedebilir
3. **Kendi Araştırmanız**: Kendi teknik ve temel analizinizi yapın
4. **Demo Hesap**: Önce demo hesaplarda test edin
5. **Sorumluluk**: Tüm yatırım kararları size aittir

Bu sistem **yatırım tavsiyesi vermez**.

## 🐛 Hata Raporlama

Hata veya öneri için GitHub Issues kullan.

## 📜 Lisans

MIT License - Oruç için özel olarak geliştirilmiştir.

## 👨‍💻 Geliştirici

OpenClaw AI Assistant tarafından Oruç için hazırlandı.

---

**Son Güncelleme**: 6 Şubat 2026
**Versiyon**: 1.0.0
