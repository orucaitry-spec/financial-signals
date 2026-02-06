"""
Finansal Sinyal Sistemi - Konfigürasyon
"""

# BIST Hisseleri - Volatil ve yüksek hacimli
BIST_SYMBOLS = [
    # Bankalar
    'GARAN.IS', 'AKBNK.IS', 'YKBNK.IS', 'ISCTR.IS', 'HALKB.IS', 'VAKBN.IS',
    # Holding
    'KCHOL.IS', 'SAHOL.IS', 'EREGL.IS', 'THYAO.IS', 'PGSUS.IS',
    # Teknoloji & Telekomünikasyon
    'ASELS.IS', 'TTKOM.IS', 'LOGO.IS', 'Karel.IS',
    # Enerji
    'TUPRS.IS', 'PETKM.IS', 'AKSEN.IS', 'ENKAI.IS',
    # Tüketim & Retail
    'BIMAS.IS', 'SISE.IS', 'TAVHL.IS', 'MGROS.IS', 'SOKM.IS',
    # Sanayi
    'VESTL.IS', 'ARCLK.IS', 'TOASO.IS', 'FROTO.IS', 'KRDMD.IS',
    # İnşaat & Emlak
    'KOZAL.IS', 'KOZAA.IS', 'GARAN.IS', 'EKGYO.IS',
    # Diğer Volatil
    'SASA.IS', 'DOHOL.IS', 'ODAS.IS', 'GENIL.IS', 'KONTR.IS',
    'ULKER.IS', 'TCELL.IS', 'ENJSA.IS', 'AEFES.IS', 'CCOLA.IS'
]

# Kripto Paralar
CRYPTO_SYMBOLS = [
    'BTC-USD',   # Bitcoin
    'ETH-USD',   # Ethereum
    'SOL-USD',   # Solana
    'BNB-USD',   # Binance Coin
    'AVAX-USD'   # Avalanche
]

# Altın ve Gümüş
METAL_SYMBOLS = [
    'GC=F',      # Gold Futures
    'SI=F',      # Silver Futures
    'GLD',       # Gold ETF
    'SLV'        # Silver ETF
]

ALL_SYMBOLS = BIST_SYMBOLS + CRYPTO_SYMBOLS + METAL_SYMBOLS

# Teknik Analiz Parametreleri
RSI_PERIOD = 14
RSI_OVERSOLD = 30
RSI_OVERBOUGHT = 70

MACD_FAST = 12
MACD_SLOW = 26
MACD_SIGNAL = 9

BOLLINGER_PERIOD = 20
BOLLINGER_STD = 2

# Momentum ve Trend
SMA_SHORT = 20
SMA_LONG = 50
EMA_PERIOD = 12

# Volume
VOLUME_MA_PERIOD = 20
VOLUME_SPIKE_THRESHOLD = 1.5  # 1.5x ortalama hacim

# Risk Yönetimi
STOP_LOSS_PERCENT = 5.0  # %5 stop-loss
TAKE_PROFIT_PERCENT = 15.0  # %15 take-profit
MAX_POSITION_SIZE = 10.0  # Portföyün %10'u

# Sinyal Skorlama
MIN_SIGNAL_SCORE = 60  # 0-100 arası, minimum 60 puan için sinyal üret

# Veri Çekme Ayarları
DATA_PERIOD = '6mo'  # 6 aylık veri
DATA_INTERVAL = '1d'  # Günlük

# Backtest Ayarları
BACKTEST_START = '2023-01-01'
BACKTEST_END = '2025-12-31'
INITIAL_CAPITAL = 100000  # 100,000 TL başlangıç sermayesi

# Heartbeat Ayarları
HEARTBEAT_MONDAY = '09:00'  # Pazartesi haftalık rapor
HEARTBEAT_FRIDAY = '17:00'  # Cuma özet

# WhatsApp Formatları
WHATSAPP_MAX_LENGTH = 4000  # WhatsApp mesaj uzunluk limiti
