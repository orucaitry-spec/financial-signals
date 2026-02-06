# Kurulum Talimatları

## Python Kurulumu Gerekli

Bu sistem Python 3.8+ gerektirir. Şu adımları izle:

### 1. Python'u İndir ve Kur

1. https://www.python.org/downloads/ adresine git
2. Windows için en son Python 3.x sürümünü indir
3. İndirdiğin dosyayı çalıştır
4. **ÖNEMLİ**: "Add Python to PATH" kutucuğunu işaretle
5. "Install Now" butonuna tıkla

### 2. Python Kurulumunu Doğrula

PowerShell veya CMD'de:

```bash
python --version
```

Eğer hala çalışmıyorsa:

```bash
py --version
```

### 3. Bağımlılıkları Yükle

```bash
cd C:\Users\orucc\.openclaw\workspace\financial-signals
pip install -r requirements.txt
```

veya

```bash
py -m pip install -r requirements.txt
```

### 4. Sistemi Test Et

```bash
python test.py
```

veya

```bash
py test.py
```

## Manuel Kurulum (Alternatif)

Eğer `requirements.txt` çalışmazsa, paketleri tek tek kur:

```bash
pip install yfinance pandas numpy ta matplotlib plotly requests python-dateutil scipy
```

## Sistem Test Sonrası

Test başarılıysa, ana uygulamayı çalıştır:

```bash
python main.py
```

## Sorun Giderme

### Python PATH'e ekli değil

Windows'ta:
1. Başlat → "Ortam değişkenlerini düzenle" yaz
2. "Sistem değişkenlerini düzenle" seç
3. "Ortam Değişkenleri" butonuna tıkla
4. "Path" değişkenini seç ve "Düzenle"
5. Python kurulum klasörünü ekle (örn: `C:\Python311\` ve `C:\Python311\Scripts\`)

### ModuleNotFoundError

```bash
pip install [eksik_modül_adı]
```

### Internet Bağlantı Hatası

Yahoo Finance API'si internet bağlantısı gerektirir. VPN veya firewall kontrolü yap.

## Docker ile Çalıştırma (İleri Seviye)

Eğer Python kurmak istemiyorsan, Docker kullanabilirsin:

```bash
# Dockerfile oluştur
docker build -t financial-signals .

# Container çalıştır
docker run -v ${PWD}/data:/app/data financial-signals
```

## Linux/Mac Kurulum

```bash
# Sanal ortam oluştur
python3 -m venv venv

# Aktifleştir
source venv/bin/activate  # Linux/Mac

# Bağımlılıkları yükle
pip install -r requirements.txt

# Çalıştır
python main.py
```

## Yardım

Sorun devam ederse:
- Python kurulumunu yeniden yap
- Administrator olarak CMD/PowerShell aç
- Antivirüs geçici olarak kapat (bazı antivirüsler Python kurulumunu engelleyebilir)
