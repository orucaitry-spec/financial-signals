// Dashboard JavaScript

// API URL'leri (GitHub raw content)
const SIGNALS_URL = '../data/signals.json';
const BACKTEST_URL = '../data/backtest_results.json';

// Sayfa yüklendiğinde
document.addEventListener('DOMContentLoaded', () => {
    loadSignals();
    loadBacktestResults();
    updateTimestamp();
});

// Son güncelleme zamanını göster
function updateTimestamp() {
    const now = new Date();
    const formatted = now.toLocaleString('tr-TR', {
        day: '2-digit',
        month: '2-digit',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
    
    document.getElementById('lastUpdate').textContent = `Son Güncelleme: ${formatted}`;
    document.getElementById('footerUpdate').textContent = formatted;
}

// Sinyalleri yükle
async function loadSignals() {
    try {
        // Demo veri - gerçek uygulamada SIGNALS_URL'den çekilecek
        const signals = generateDemoSignals();
        
        displayStats(signals);
        displayBuySignals(signals.filter(s => s.signal === 'BUY'));
        displaySellSignals(signals.filter(s => s.signal === 'SELL'));
        
    } catch (error) {
        console.error('Sinyal yükleme hatası:', error);
        showError('buySignalsList', 'Sinyaller yüklenemedi');
        showError('sellSignalsList', 'Sinyaller yüklenemedi');
    }
}

// İstatistikleri göster
function displayStats(signals) {
    const buySignals = signals.filter(s => s.signal === 'BUY');
    const sellSignals = signals.filter(s => s.signal === 'SELL');
    const avgScore = signals.length > 0 
        ? (signals.reduce((sum, s) => sum + s.score, 0) / signals.length).toFixed(1)
        : 0;
    
    document.getElementById('totalSignals').textContent = signals.length;
    document.getElementById('buySignals').textContent = buySignals.length;
    document.getElementById('sellSignals').textContent = sellSignals.length;
    document.getElementById('avgScore').textContent = avgScore;
}

// AL sinyallerini göster
function displayBuySignals(signals) {
    const container = document.getElementById('buySignalsList');
    
    if (signals.length === 0) {
        container.innerHTML = '<p class="loading">Şu anda aktif AL sinyali bulunmuyor.</p>';
        return;
    }
    
    container.innerHTML = signals
        .slice(0, 10)
        .map(signal => createSignalCard(signal))
        .join('');
}

// SAT sinyallerini göster
function displaySellSignals(signals) {
    const container = document.getElementById('sellSignalsList');
    
    if (signals.length === 0) {
        container.innerHTML = '<p class="loading">Şu anda aktif SAT sinyali bulunmuyor.</p>';
        return;
    }
    
    container.innerHTML = signals
        .slice(0, 5)
        .map(signal => createSignalCard(signal))
        .join('');
}

// Sinyal kartı oluştur
function createSignalCard(signal) {
    const typeClass = signal.signal.toLowerCase();
    const typeText = signal.signal === 'BUY' ? 'AL' : 'SAT';
    const emoji = signal.signal === 'BUY' ? '🟢' : '🔴';
    
    return `
        <div class="signal-card ${typeClass}">
            <div class="signal-header">
                <div>
                    <div class="signal-symbol">${signal.symbol}</div>
                    <span class="signal-type ${typeClass}">${emoji} ${typeText}</span>
                </div>
                <div class="signal-score">${signal.score}/100</div>
            </div>
            
            <div class="signal-details">
                <div class="detail-item">
                    <div class="detail-label">Fiyat</div>
                    <div class="detail-value">${signal.price}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Stop-Loss</div>
                    <div class="detail-value">${signal.risk_metrics.stop_loss}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Take-Profit</div>
                    <div class="detail-value">${signal.risk_metrics.take_profit}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Risk/Reward</div>
                    <div class="detail-value">${signal.risk_metrics.risk_reward_ratio}</div>
                </div>
            </div>
            
            <div class="signal-details">
                <div class="detail-item">
                    <div class="detail-label">RSI</div>
                    <div class="detail-value">${signal.indicators.RSI}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">MACD Diff</div>
                    <div class="detail-value">${signal.indicators.MACD_Diff}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Volume Ratio</div>
                    <div class="detail-value">${signal.indicators.Volume_Ratio}x</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">ROC</div>
                    <div class="detail-value">${signal.indicators.ROC}%</div>
                </div>
            </div>
            
            <div class="signal-reasons">
                <h4>Sebepler:</h4>
                <ul>
                    ${signal.reasons.slice(0, 4).map(r => `<li>${r}</li>`).join('')}
                </ul>
            </div>
        </div>
    `;
}

// Backtest sonuçlarını yükle
async function loadBacktestResults() {
    try {
        // Demo veri
        const results = {
            total_return_percent: 45.23,
            win_rate_percent: 66.7,
            total_trades: 87,
            max_drawdown_percent: 8.3
        };
        
        displayBacktestResults(results);
        
    } catch (error) {
        console.error('Backtest yükleme hatası:', error);
    }
}

// Backtest sonuçlarını göster
function displayBacktestResults(results) {
    const returnEl = document.getElementById('totalReturn');
    returnEl.textContent = `${results.total_return_percent > 0 ? '+' : ''}${results.total_return_percent}%`;
    returnEl.className = results.total_return_percent > 0 ? 'backtest-value positive' : 'backtest-value negative';
    
    document.getElementById('winRate').textContent = `%${results.win_rate_percent}`;
    document.getElementById('totalTrades').textContent = results.total_trades;
    document.getElementById('maxDrawdown').textContent = `%${results.max_drawdown_percent}`;
}

// Hata mesajı göster
function showError(elementId, message) {
    document.getElementById(elementId).innerHTML = `<p class="loading">⚠️ ${message}</p>`;
}

// Demo sinyaller üret (test için)
function generateDemoSignals() {
    return [
        {
            symbol: 'GARAN.IS',
            signal: 'BUY',
            score: 85.2,
            price: 25.40,
            indicators: {
                RSI: 32.5,
                MACD_Diff: 0.15,
                Volume_Ratio: 2.1,
                ROC: 8.5,
                BB_Position: 0.25
            },
            risk_metrics: {
                stop_loss: 24.13,
                take_profit: 29.21,
                support: 23.80,
                resistance: 26.50,
                risk_reward_ratio: 3.0
            },
            reasons: [
                '🟢 RSI aşırı satım: 32.5',
                '🟢 MACD pozitif kesişim',
                '🟢 Yüksek hacim: 2.1x',
                '🟢 Güçlü yükseliş trendi'
            ]
        },
        {
            symbol: 'BTC-USD',
            signal: 'BUY',
            score: 78.5,
            price: 65420,
            indicators: {
                RSI: 38.2,
                MACD_Diff: 0.08,
                Volume_Ratio: 1.8,
                ROC: 12.3,
                BB_Position: 0.30
            },
            risk_metrics: {
                stop_loss: 62149,
                take_profit: 75233,
                support: 61000,
                resistance: 68000,
                risk_reward_ratio: 3.0
            },
            reasons: [
                '🟢 RSI aşırı satım bölgesine yakın',
                '🟢 MACD pozitif kesişim',
                '🟢 Pozitif momentum: 12.3%',
                '🟢 Destek seviyesinde'
            ]
        },
        {
            symbol: 'THYAO.IS',
            signal: 'BUY',
            score: 72.8,
            price: 145.50,
            indicators: {
                RSI: 42.1,
                MACD_Diff: 0.05,
                Volume_Ratio: 1.6,
                ROC: 6.8,
                BB_Position: 0.35
            },
            risk_metrics: {
                stop_loss: 138.23,
                take_profit: 167.33,
                support: 140.00,
                resistance: 152.00,
                risk_reward_ratio: 3.0
            },
            reasons: [
                '🟢 Fiyat SMA20 üzerinde',
                '🟡 RSI nötr: 42.1',
                '🟢 Pozitif momentum',
                '🟢 Alt Bollinger\'a yakın'
            ]
        },
        {
            symbol: 'AKBNK.IS',
            signal: 'SELL',
            score: 28.5,
            price: 32.80,
            indicators: {
                RSI: 78.5,
                MACD_Diff: -0.12,
                Volume_Ratio: 0.9,
                ROC: -4.2,
                BB_Position: 0.85
            },
            risk_metrics: {
                stop_loss: 34.44,
                take_profit: 27.88,
                support: 30.50,
                resistance: 34.00,
                risk_reward_ratio: 3.0
            },
            reasons: [
                '🔴 RSI aşırı alım: 78.5',
                '🔴 MACD negatif kesişim',
                '🔴 Üst Bollinger\'a yakın',
                '🔴 Negatif momentum'
            ]
        }
    ];
}

// Otomatik yenileme (her 5 dakikada bir)
setInterval(() => {
    loadSignals();
    loadBacktestResults();
    updateTimestamp();
}, 5 * 60 * 1000);
