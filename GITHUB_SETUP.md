# GitHub Repository Kurulum Talimatları

## 1. GitHub'da Yeni Repo Oluştur

1. https://github.com/new adresine git
2. Repository adı: **financial-signals**
3. Açıklama: "Financial market tracking and buy/sell signal system for Oruç"
4. Public seç (GitHub Pages için)
5. "Create repository" butonuna tıkla

## 2. Local Repo'yu GitHub'a Push Et

Terminalde şu komutları çalıştır:

```bash
cd C:\Users\orucc\.openclaw\workspace\financial-signals

# Remote ekle (GitHub'daki repo URL'ini kullan)
git remote add origin https://github.com/[username]/financial-signals.git

# Ana branch'i push et
git push -u origin main
```

## 3. GitHub Pages'i Aktifleştir

1. GitHub repo sayfasına git: https://github.com/[username]/financial-signals
2. **Settings** sekmesine tıkla
3. Sol menüden **Pages** seç
4. **Source** kısmında:
   - Branch: `main` seç
   - Folder: `/dashboard` seç (veya root seçip index.html'i dashboard klasöründen root'a taşı)
5. **Save** butonuna tıkla
6. Birkaç dakika bekle, dashboard yayınlanacak

Dashboard URL: `https://[username].github.io/financial-signals/`

## 4. Alternatif: GitHub Pages için Root Yapılandırması

Eğer `/dashboard` klasörü çalışmazsa, dosyaları root'a taşı:

```bash
cd C:\Users\orucc\.openclaw\workspace\financial-signals

# Dashboard dosyalarını root'a kopyala
copy dashboard\index.html .
copy dashboard\style.css .
copy dashboard\script.js .

# Commit ve push
git add .
git commit -m "Move dashboard to root for GitHub Pages"
git push
```

Sonra GitHub Pages ayarlarında folder'ı `/ (root)` seç.

## 5. İlk Test Verisi Oluştur

Canlı dashboard için test verileri:

```bash
cd C:\Users\orucc\.openclaw\workspace\financial-signals
python test.py
```

Bu komut sistemi test edip örnek sinyal dosyaları oluşturur.

## 6. Otomatik Güncelleme (GitHub Actions - Opsiyonel)

Dashboard'u otomatik güncellemek için `.github/workflows/update.yml` oluştur:

```yaml
name: Update Signals Daily

on:
  schedule:
    - cron: '0 6 * * 1-5'  # Hafta içi her gün 09:00 (UTC+3)
  workflow_dispatch:  # Manuel tetikleme

jobs:
  update:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      
      - name: Install dependencies
        run: pip install -r requirements.txt
      
      - name: Run signal generation
        run: python main.py
      
      - name: Commit and push
        run: |
          git config --local user.email "action@github.com"
          git config --local user.name "GitHub Action"
          git add data/
          git commit -m "Auto-update signals" || exit 0
          git push
```

Bu GitHub Actions workflow'u her gün otomatik olarak sinyalleri güncelleyecek.

## 7. Repository Secret'ları (İleri Seviye)

Eğer private API key'ler kullanacaksan:

1. GitHub repo → Settings → Secrets and variables → Actions
2. **New repository secret** butonuna tıkla
3. API key'lerini ekle

## Özet Checklist

- [ ] GitHub'da `financial-signals` repo'su oluştur
- [ ] Local repo'yu push et
- [ ] GitHub Pages'i aktifleştir
- [ ] Dashboard URL'ini test et
- [ ] `test.py` çalıştır
- [ ] İlk sinyalleri üret
- [ ] (Opsiyonel) GitHub Actions kur

## Yardım

Eğer sorun yaşarsan:
1. GitHub repo'nun public olduğundan emin ol
2. Settings → Pages kısmında yeşil başarı mesajını bekle
3. Dashboard URL'yi incognito modda aç (cache sorunu olabilir)

**Not**: GitHub Pages yayınlanması 2-5 dakika sürebilir.
