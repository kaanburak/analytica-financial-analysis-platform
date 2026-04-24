import matplotlib.pyplot as plt
import io
import base64

def fig_to_base64(fig):
    """Bir Matplotlib figürünü Base64 string'ine çevirir."""
    buf = io.BytesIO()
    fig.savefig(buf, format='png', facecolor=fig.get_facecolor())
    buf.seek(0)
    image_base64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close(fig)
    return f'data:image/png;base64,{image_base64}'

def create_momentum_plot(dates, prices, momentum, ticker):
    """Fiyat ve momentum grafiği oluşturur."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True, facecolor='#1B2135')
    fig.suptitle(f'{ticker} Fiyat ve Momentum Analizi', color='white', fontsize=16)
    
    ax1.plot(dates, prices, label='Kapanış Fiyatı', color='#3A86FF')
    ax1.set_ylabel('Fiyat ($)', color='white')
    ax1.legend()
    ax1.grid(True, linestyle='--', alpha=0.2)
    ax1.set_facecolor('#121828')
    ax1.tick_params(axis='y', colors='white')
    ax1.spines['top'].set_color('#555')
    ax1.spines['bottom'].set_color('#555')
    ax1.spines['left'].set_color('#555')
    ax1.spines['right'].set_color('#555')

    ax2.plot(dates, momentum, label='Momentum (Türev)', color='#3DDC97')
    ax2.set_ylabel('Momentum', color='white')
    ax2.axhline(0, color='#FF3366', linestyle='--', linewidth=1)
    ax2.legend()
    ax2.grid(True, linestyle='--', alpha=0.2)
    ax2.set_facecolor('#121828')
    ax2.tick_params(axis='x', colors='white')
    ax2.tick_params(axis='y', colors='white')
    ax2.spines['top'].set_color('#555')
    ax2.spines['bottom'].set_color('#555')
    ax2.spines['left'].set_color('#555')
    ax2.spines['right'].set_color('#555')

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    return fig

def create_interpolation_plot(interp_data, ticker):
    """İnterpolasyon sonuçlarını gösteren bir grafik oluşturur."""
    fig, ax = plt.subplots(figsize=(10, 6), facecolor='#1B2135')
    fig.suptitle(f'{ticker} İnterpolasyon Karşılaştırması', color='white', fontsize=16)

    ax.plot(interp_data['days_range'], interp_data['linear_predicted'], label='Doğrusal (Linear)', color='#FFC300', linestyle='--')
    ax.plot(interp_data['days_range'], interp_data['cubic_predicted'], label='Kübik (Cubic)', color='#FF5733', linestyle='--')
    ax.plot(interp_data['days_range'], interp_data['original_prices'], label='Orijinal Veri', color='#3A86FF', alpha=0.5, marker='.', markersize=4)
    ax.plot(interp_data['sparse_days'], interp_data['sparse_prices'], 'o', color='white', markersize=6, label='Kullanılan Veri Noktaları')
    
    ax.set_xlabel('Günler (Temsili)', color='white')
    ax.set_ylabel('Fiyat ($)', color='white')
    ax.legend()
    ax.grid(True, linestyle='--', alpha=0.2)
    ax.set_facecolor('#121828')
    ax.tick_params(axis='x', colors='white')
    ax.tick_params(axis='y', colors='white')
    ax.spines['top'].set_color('#555')
    ax.spines['bottom'].set_color('#555')
    ax.spines['left'].set_color('#555')
    ax.spines['right'].set_color('#555')

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    return fig

def create_optimization_pie_chart(weights, tickers):
    """Optimal portföy dağılımını gösteren bir pasta grafiği oluşturur."""
    fig, ax = plt.subplots(figsize=(8, 8), facecolor='#1B2135')
    ax.set_title('Optimal Portföy Dağılımı', color='white', fontsize=16)
    
    threshold = 0.01
    filtered_weights = [w for w in weights if w >= threshold]
    filtered_tickers = [tickers[i] for i, w in enumerate(weights) if w >= threshold]
    
    others_sum = sum(w for w in weights if w < threshold)
    if others_sum > 0:
        filtered_weights.append(others_sum)
        filtered_tickers.append('Diğerleri')

    wedges, texts, autotexts = ax.pie(
        filtered_weights, 
        autopct='%1.1f%%', 
        startangle=90,
        pctdistance=0.85,
        textprops={'color': 'white', 'weight': 'bold'}
    )
    
    centre_circle = plt.Circle((0,0),0.70,fc='#1B2135')
    fig.gca().add_artist(centre_circle)
    
    legend = ax.legend(wedges, filtered_tickers, title="Hisseler", loc="center", bbox_to_anchor=(0.5, 0.5),
              prop={'size': 10, 'weight': 'bold'}, title_fontproperties={'weight':'bold', 'size': 12})
    plt.setp(legend.get_texts(), color='white')
    plt.setp(legend.get_title(), color='white')

    ax.axis('equal')
    plt.tight_layout()
    return fig

def create_ode_plot(time_points, capital_values, initial_capital, years):
    """Yatırım büyüme simülasyonunu gösteren bir grafik oluşturur."""
    fig, ax = plt.subplots(figsize=(10, 6), facecolor='#1B2135')
    fig.suptitle('Yatırım Büyüme Simülatörü (ODE Çözümü)', color='white', fontsize=16)

    ax.plot(time_points, capital_values, label='Yatırım Değeri', color='#8338ec', linewidth=2.5)
    
    ax.set_xlabel('Yıl', color='white')
    ax.set_ylabel('Toplam Anapara ($)', color='white')
    ax.legend()
    ax.grid(True, linestyle='--', alpha=0.2)
    ax.set_facecolor('#121828')
    ax.tick_params(axis='x', colors='white')
    ax.tick_params(axis='y', colors='white')
    ax.spines['top'].set_color('#555')
    ax.spines['bottom'].set_color('#555')
    ax.spines['left'].set_color('#555')
    ax.spines['right'].set_color('#555')
    
    final_capital = capital_values[-1][0]
    ax.text(years, final_capital, f' ${final_capital:,.0f}', color='#3DDC97', weight='bold')

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    return fig