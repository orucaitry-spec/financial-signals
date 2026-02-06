"""
Quick Run Script - Tek komutla çalıştır
"""

import subprocess
import sys
import os

def check_python():
    """Python versiyonu kontrol et"""
    print("🔍 Python kontrol ediliyor...")
    version = sys.version_info
    print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 veya üzeri gerekli!")
        return False
    return True

def install_requirements():
    """Bağımlılıkları yükle"""
    print("\n📦 Bağımlılıklar kontrol ediliyor...")
    
    try:
        # Gerekli modülleri import etmeyi dene
        import yfinance
        import pandas
        import ta
        print("✅ Tüm modüller kurulu")
        return True
    except ImportError:
        print("⚠️ Bazı modüller eksik. Yükleniyor...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            print("✅ Bağımlılıklar yüklendi")
            return True
        except:
            print("❌ Bağımlılıklar yüklenemedi")
            print("Manuel yüklemek için: pip install -r requirements.txt")
            return False

def create_data_folder():
    """Data klasörü oluştur"""
    if not os.path.exists('data'):
        os.makedirs('data')
        print("✅ Data klasörü oluşturuldu")

def run_main():
    """Ana programı çalıştır"""
    print("\n" + "="*60)
    print("🚀 FİNANSAL SİNYAL SİSTEMİ BAŞLIYOR")
    print("="*60 + "\n")
    
    try:
        # main.py'yi import et ve çalıştır
        from main import main
        main()
    except Exception as e:
        print(f"\n❌ Hata: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

def main():
    """Ana fonksiyon"""
    print("\n" + "="*60)
    print("⚡ HIZLI BAŞLATMA")
    print("="*60)
    
    # 1. Python kontrol
    if not check_python():
        return
    
    # 2. Bağımlılıkları kontrol/yükle
    if not install_requirements():
        return
    
    # 3. Data klasörü oluştur
    create_data_folder()
    
    # 4. Ana programı çalıştır
    run_main()
    
    print("\n" + "="*60)
    print("✅ İşlem tamamlandı!")
    print("="*60)
    print("\n📁 Sinyaller: data/whatsapp_report.txt")
    print("📊 Dashboard: https://[username].github.io/financial-signals/")

if __name__ == "__main__":
    main()
