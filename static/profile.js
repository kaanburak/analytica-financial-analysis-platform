document.addEventListener('DOMContentLoaded', async function() {
    
    const summaryContainer = document.getElementById('portfolio-summary-container');
    const detailsContainer = document.getElementById('stock-details-container');
    const dashboardContainer = document.getElementById('dashboard-results');
    const dateElement = document.getElementById('summary-date');

    const today = new Date();
    const options = { year: 'numeric', month: 'long', day: 'numeric', weekday: 'long' };
    dateElement.textContent = `Durum: ${today.toLocaleDateString('tr-TR', options)}`;

    const portfolio = JSON.parse(localStorage.getItem('userPortfolio')) || [];
    
    if (portfolio.length === 0) {
        summaryContainer.innerHTML = '<p class="empty-portfolio-msg">Görüntülenecek portföy verisi yok.<br><a href="/">Ana sayfaya gidip</a> portföy oluşturun.</p>';
        detailsContainer.innerHTML = '';
        dashboardContainer.innerHTML = '<p class="empty-portfolio-msg">Analiz için portföy gerekli.</p>';
        return;
    }

    summaryContainer.innerHTML = '<p class="loading-msg">Özet verileri hesaplanıyor...</p>';
    detailsContainer.innerHTML = '<p class="loading-msg">Detaylar hesaplanıyor...</p>';
    dashboardContainer.innerHTML = '<p class="loading-msg">Sayısal analizler yapılıyor...</p>';

    try {
        const response = await fetch('/get_full_analysis', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ portfolio: portfolio })
        });
        
        const results = await response.json();

        if (!response.ok) { throw new Error(results.error || 'Bilinmeyen bir sunucu hatası oluştu.'); }

       
        const summary_html = `<div class="summary-item"><span class="label">Toplam Yatırım:</span><span class="value">${results.total_investment.toLocaleString('tr-TR', {minimumFractionDigits: 2, maximumFractionDigits: 2})} TL</span></div><div class="summary-item"><span class="label">Günlük Değişim (%):</span><span class="value ${results.total_daily_change_pct >= 0 ? 'positive' : 'negative'}">${results.total_daily_change_pct.toFixed(2)}%</span></div><div class="summary-item"><span class="label">Günlük Kar/Zarar:</span><span class="value ${results.total_daily_pl >= 0 ? 'positive' : 'negative'}">${results.total_daily_pl.toLocaleString('tr-TR', {minimumFractionDigits: 2, maximumFractionDigits: 2})} TL</span></div>`;
        summaryContainer.innerHTML = summary_html;
        detailsContainer.innerHTML = '';
        results.stock_details.forEach(stock => {
            const item_html = `<div class="stock-item"><span><strong>${stock.ticker}</strong></span><span>${stock.amount.toLocaleString('tr-TR')} TL</span><span class="value ${stock.daily_pl >= 0 ? 'positive' : 'negative'}">${stock.daily_pl.toLocaleString('tr-TR', {minimumFractionDigits: 2, maximumFractionDigits: 2})} TL (${stock.daily_change_pct.toFixed(2)}%)</span><span class="value">${stock.current_value.toLocaleString('tr-TR', {minimumFractionDigits: 2, maximumFractionDigits: 2})} TL</span></div>`;
            detailsContainer.innerHTML += item_html;
        });

       
        dashboardContainer.innerHTML = '';
        const createCard = (title, content) => {
            const card = document.createElement('div');
            card.classList.add('card');
            card.innerHTML = `<h3>${title}</h3>${content}`;
            dashboardContainer.appendChild(card);
        };
        
        
        if (results.optimization_plot) {
            let weights_html = '<ul>';
            for (const [ticker, weight] of Object.entries(results.optimal_weights)) { weights_html += `<li><strong>${ticker}:</strong> ${weight}</li>`; }
            weights_html += '</ul>';
            createCard('Maksimum Sharpe Portföyü (Optimizasyon)', `
                <p class="interpretation"><strong>Nasıl Yorumlanır:</strong> Bu analiz, geçmiş verilere bakarak, aldığınız riske göre en verimli getiriyi sağlayacak portföy dağılımını önerir. Eğer bir hisse geçmişte çok baskın bir performans sergilemişse, algoritma ağırlığı ona verecektir.</p>
                <div class="stat-grid"><div><span>Beklenen Yıllık Getiri</span><div class="stat-value">${results.expected_return}</div></div><div><span>Beklenen Yıllık Risk</span><div class="stat-value">${results.expected_volatility}</div></div><div><span>Sharpe Oranı</span><div class="stat-value">${results.sharpe_ratio}</div></div></div>
                <h4>Önerilen Optimal Ağırlıklar</h4>${weights_html}
                <div class="plot-container"><img src="${results.optimization_plot}" alt="Optimizasyon Grafiği" style="width:50%; margin:auto; display:block;"></div>`);
        }

        createCard('Hedef Getirili Portföy (Lineer Sistem)', `
            <p class="interpretation"><strong>Nasıl Yorumlanır:</strong> 'Ben yıllık %40 kazanmak istiyorum' dediğinizde, bu hedefe ulaşmak için matematiksel olarak en az riskli hisse dağılımının ne olduğunu söyler. Bu, optimizasyonun 'en verimli' sonucundan farklı olabilir.</p>
            <ul>${Object.entries(results.target_return_weights).map(([t,w]) => `<li><strong>${t}:</strong> ${w}</li>`).join('')}</ul>`);
        
        createCard('Performans: Solve vs. LU Ayrışımı', `<p class="interpretation"><strong>Nasıl Yorumlanır:</strong> Bu kart, projenin motorunun ne kadar verimli olduğunu gösterir. LU Ayrışımı tekniğinin, aynı hesaplamayı yüzlerce kez yapması gerektiğinde standart metoda göre ne kadar ezici bir hız avantajı olduğunu kanıtlar.</p><div class="stat-grid"><div><span>Standart Solve</span><div class="stat-value">${results.np_solve_time}</div></div><div><span>LU Ayrışımı</span><div class="stat-value positive">${results.lu_solve_time}</div></div></div>`);
        
        createCard('Zımni Oynaklık (Kök Bulma)', `<p class="interpretation"><strong>Nasıl Yorumlanır:</strong> Bu, hissenizin 'heyecan' seviyesidir. <strong>Yüksek bir yüzde (Kırmızı)</strong>, piyasanın yakın gelecekte bu hissede büyük fiyat zıplamaları beklediğini gösterir. <strong>Düşük bir yüzde (Yeşil)</strong>, piyasanın daha sakin bir dönem beklediğini gösterir.</p><div class="stat-card ${results.volatility_level}"><div class="stat-value">${results.implied_volatility}</div></div>`);

        createCard('Fiyat ve Momentum (Sayısal Türev)', `<p class="interpretation"><strong>Nasıl Yorumlanır:</strong> Bu grafik, hissenizin 'gücünü' veya 'gazını' gösterir. Yeşil momentum çizgisi sıfırın üzerindeyse, hisse yükseliş trendindedir; ne kadar yüksekse, 'gazı' o kadar çoktur. Sıfırın altına inerse, 'fren yaptığını' gösterir.</p><div class="plot-container"><img src="${results.momentum_plot}" alt="Momentum Grafiği" style="width:100%;"></div>`);
        
        createCard('İnterpolasyon Karşılaştırması', `<p class="interpretation"><strong>Nasıl Yorumlanır:</strong> Bu analiz, veri setindeki boşlukların (örn. hafta sonu) nasıl doldurulabileceğini gösterir. Kübik (kırmızı) çizginin, Doğrusal (sarı) çizgiye göre daha 'akıllı' ve yumuşak tahminler yaptığını gösterir.</p><div class="plot-container"><img src="${results.interpolation_plot}" alt="İnterpolasyon Grafiği" style="width:100%;"></div>`);

        createCard('Kümülatif Değer (İntegral)', `<p class="interpretation"><strong>Nasıl Yorumlanır:</strong> Bu sayı, hissenin seçilen periyot boyunca 'piyasada kapladığı yeri' gösteren kümülatif bir puandır. İki hisseyi karşılaştırırken, bu değeri daha yüksek olanın genel olarak daha yüksek bir fiyat seviyesinde hareket ettiğini anlayabilirsiniz.</p><div class="stat-card"><div class="stat-value">${results.integral_value}</div></div>`);

        createCard('Yatırım Büyüme Simülatörü (ODE)', `<p class="interpretation"><strong>Nasıl Yorumlanır:</strong> Bu simülasyon, 'Sabırlı yatırımcı olsaydım ne olurdu?' sorusunun cevabıdır. Düzenli eklemeler ve bileşik faizin gücüyle, küçük birikimlerin bile uzun vadede nasıl devasa bir anaparaya dönüşebileceğini net bir şekilde gösterir.</p><div class="plot-container"><img src="${results.ode_plot}" alt="ODE Grafiği" style="width:100%;"></div>`);


    } catch (error) {
        console.error('Profil verileri alınırken hata oluştu:', error);
        dashboardContainer.innerHTML = `<div class="card error-card"><p class="error-msg">Analiz verileri alınırken bir hata oluştu: ${error.message}</p></div>`;
    }
});