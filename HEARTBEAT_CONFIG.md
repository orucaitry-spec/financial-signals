# Finansal Sinyal Sistemi - Heartbeat Yapılandırması

## Günlük Kontroller

### Her Gün 18:00 - Aktif Sinyal Kontrolü
```bash
cd C:\Users\orucc\.openclaw\workspace\financial-signals
python -c "from data_collector import DataCollector; from signal_generator import SignalGenerator, format_signal_for_whatsapp; collector = DataCollector(); data = collector.fetch_all_data(); generator = SignalGenerator(); signals = generator.generate_all_signals(data); buy_signals = [s for s in signals if s['signal'] == 'BUY'][:3]; print('\n🎯 GÜNLÜK SİNYAL KONTROLÜ\n'); [print(format_signal_for_whatsapp(s)) for s in buy_signals] if buy_signals else print('ℹ️ Aktif sinyal yok')"
```

### Pazartesi 09:00 - Haftalık Rapor
```bash
cd C:\Users\orucc\.openclaw\workspace\financial-signals
python main.py
# WhatsApp raporu otomatik oluşturulur: data/whatsapp_report.txt
```

### Cuma 17:00 - Haftalık Özet
```bash
cd C:\Users\orucc\.openclaw\workspace\financial-signals
python -c "from datetime import datetime; print(f'\n📊 HAFTALIK KAPANIŞ ÖZETİ\n🕐 {datetime.now().strftime(\"%d.%m.%Y %H:%M\")}\n\n✅ Bu hafta için sinyaller tamamlandı.\n💼 Haftalık performans raporu Pazartesi 09:00\'da gelecek.\n\n📈 İyi hafta sonları!')"
```

## HEARTBEAT.md için Yapılandırma

Workspace root'daki `HEARTBEAT.md` dosyasına ekle:

```markdown
## 💼 Finansal Sinyal Sistemi

### Günlük (18:00)
- Aktif sinyalleri kontrol et
- En iyi 3 AL sinyalini göster
- Önemli varsa WhatsApp'tan bildir

### Pazartesi (09:00)
- Tam sistem taraması
- Tüm varlıkları analiz et
- Haftalık rapor oluştur
- WhatsApp'tan özet gönder

### Cuma (17:00)
- Haftalık özet
- Performans durumu
- Hafta sonu mesajı
```

## Manuel Çalıştırma

Dilediğin zaman manuel olarak çalıştırmak için:

```bash
cd C:\Users\orucc\.openclaw\workspace\financial-signals
python main.py
```

Bu komut:
1. Tüm veriyi çeker (BIST, Kripto, Altın/Gümüş)
2. Teknik analiz yapar
3. Sinyalleri üretir
4. WhatsApp raporu hazırlar
5. (İsteğe bağlı) Backtest çalıştırır

## WhatsApp Entegrasyonu

Heartbeat mesajlarını WhatsApp'a göndermek için OpenClaw'ın `message` tool'unu kullan:

```python
# Örnek heartbeat mesajı
message = """
📊 HAFTALlK FİNANSAL RAPOR
🕐 6 Şubat 2026, 09:00

🟢 EN İYİ 5 AL SİNYALİ:

1. GARAN.IS
   💰 25.40 TL | 📊 85/100
   🛑 SL: 24.13 | 🎯 TP: 29.21

2. BTC-USD
   💰 $65,420 | 📊 78/100
   🛑 SL: $62,149 | 🎯 TP: $75,233

...

⚠️ Bu bir yatırım tavsiyesi değildir.
"""

# WhatsApp'a gönder
# message tool kullanarak Oruç'a gönder
```

## Data Klasörü

Sistem otomatik olarak `data/` klasörü oluşturur:

```
financial-signals/data/
├── signals.json          # Güncel sinyaller
├── backtest_results.json # Backtest sonuçları
├── whatsapp_report.txt   # WhatsApp raporu
└── market_data.json      # Ham piyasa verisi (opsiyonel)
```

## GitHub Pages Dashboard

Dashboard otomatik olarak `data/signals.json` dosyasını okur.
Her çalıştırmada bu dosya güncellenir ve dashboard yenilenir.

URL: https://[username].github.io/financial-signals/

## Hata Durumları

Eğer veri çekilemezse veya hata oluşursa:
- Heartbeat sessizce geçer (HEARTBEAT_OK döner)
- Kritik hatalarda Oruç'a bildirim gönder
- Log dosyası: `data/error.log` (oluşturulacak)

## Performans

- Tek tarama: ~2-3 dakika (50+ varlık için)
- Backtest: ~5-10 dakika (2+ yıllık veri için)
- Dashboard güncelleme: Anında (static dosya)
