# Hızlı Başlangıç Kılavuzu

Oruç için finansal sinyal sistemini 5 dakikada kurmanın yolu!

## ⚡ Hızlı Kurulum

### 1. Python'u Kontrol Et (1 dk)

```bash
python --version
```

Python yoksa: https://www.python.org/downloads/ → İndir → Kur (**"Add to PATH" seçeneğini işaretle!**)

### 2. Bağımlılıkları Yükle (2 dk)

```bash
cd C:\Users\orucc\.openclaw\workspace\financial-signals
pip install -r requirements.txt
```

### 3. Çalıştır! (2 dk)

```bash
python main.py
```

✅ Sistem:
- Veri toplar (BIST, Kripto, Altın/Gümüş)
- Teknik analiz yapar
- AL/SAT sinyalleri üretir
- WhatsApp raporu hazırlar

---

## 📱 İlk Sinyallerini Al

Program çalıştıktan sonra:

```
data/whatsapp_report.txt
```

Bu dosyayı aç → Kopyala → WhatsApp'a yapıştır

---

## 🌐 Dashboard'u Kur

### GitHub'da Repo Oluştur

1. https://github.com/new
2. Repo adı: `financial-signals`
3. Public seç
4. Create repository

### Push Et

```bash
cd C:\Users\orucc\.openclaw\workspace\financial-signals
git remote add origin https://github.com/[username]/financial-signals.git
git push -u origin main
```

### GitHub Pages Aktifleştir

1. Repo → Settings → Pages
2. Branch: `main`
3. Folder: `/ (root)` veya `/dashboard`
4. Save

Dashboard URL: `https://[username].github.io/financial-signals/`

---

## 🔄 Günlük Kullanım

### Manuel Çalıştırma

Her zaman:

```bash
cd C:\Users\orucc\.openclaw\workspace\financial-signals
python main.py
```

### Otomatik (Heartbeat ile)

Workspace root'daki `HEARTBEAT.md` dosyasına ekle:

```markdown
## 💼 Finansal Sinyaller

### Pazartesi 09:00
python C:\Users\orucc\.openclaw\workspace\financial-signals\main.py

### Cuma 17:00
Haftalık özet raporu
```

---

## 🎯 Ne Yapabilirsin?

### Günlük Sinyaller

```bash
python main.py
```

→ `data/whatsapp_report.txt` açılır, en iyi sinyalleri gösterir

### Backtest (Geçmiş Performans)

Program içinde "Backtest çalıştır?" sorusuna `e` cevabı ver.

→ 2023-2025 arası strateji ne kadar kazandırırdı gösterir

### Dashboard'u Güncelle

```bash
python main.py
git add data/
git commit -m "Update signals"
git push
```

→ GitHub Pages otomatik güncellenir (2-5 dk)

---

## 🆘 Sorun mu Var?

### Python bulunamadı

```bash
where python
```

Sonuç yoksa Python'u yeniden kur: https://www.python.org/downloads/

### Modül hatası (ModuleNotFoundError)

```bash
pip install [modül_adı]
```

### Veri çekemiyor

- İnternet bağlantını kontrol et
- VPN kapalı mı?
- Yahoo Finance erişilebilir mi?

### Dashboard göstermiyor

- GitHub Pages aktif mi? (Settings → Pages)
- Dosyalar push edildi mi? (`git push`)
- 5 dakika bekle (GitHub Pages yayınlanması zaman alabilir)

---

## 📚 Daha Fazla Bilgi

- **README.md**: Tam dokümantasyon
- **INSTALL.md**: Detaylı kurulum
- **GITHUB_SETUP.md**: GitHub yapılandırması
- **HEARTBEAT_CONFIG.md**: Otomatik çalıştırma

---

## 🎉 İlk Çalıştırma

```bash
cd C:\Users\orucc\.openclaw\workspace\financial-signals
python test.py
```

Bu komut sistemi test eder. Tüm testler başarılıysa:

```bash
python main.py
```

İlk sinyallerin hazır! 🚀

---

**İyi kazançlar! 💰**
