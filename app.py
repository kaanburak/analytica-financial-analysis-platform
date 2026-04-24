import matplotlib
matplotlib.use('Agg')

from flask import Flask, render_template, request, jsonify
import yfinance as yf
import pandas as pd
import numpy as np
# MODÜLLER
from numerical_methods.differentiation import calculate_momentum
from numerical_methods.interpolation import perform_interpolation
from numerical_methods.plotting import create_momentum_plot, create_interpolation_plot, create_optimization_pie_chart, create_ode_plot, fig_to_base64
from numerical_methods.root_finding import calculate_implied_volatility
from numerical_methods.optimization import optimize_portfolio
from numerical_methods.linear_systems import solve_for_target_return, compare_lu_vs_solve
from numerical_methods.integration import calculate_integral
from numerical_methods.ode_solver import simulate_investment_growth

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/profile')
def profile_page():
    return render_template('profile.html')

@app.route('/get_full_analysis', methods=['POST'])
def get_full_analysis():
    try:
        data = request.get_json()
        portfolio = data.get('portfolio')
        if not portfolio:
            return jsonify({'error': 'Portföy verisi bulunamadı.'}), 400

        tickers = [stock['ticker'] for stock in portfolio]
        amounts = {stock['ticker']: stock['amount'] for stock in portfolio}

        
        hist_2d = yf.download(tickers, period="2d", interval="1d", auto_adjust=True) 
        if hist_2d.empty or len(hist_2d) < 2:
            return jsonify({'error': 'Günlük değişim için yeterli veri çekilemedi.'}), 400
        
        last_prices = hist_2d['Close'].iloc[-1]
        prev_prices = hist_2d['Close'].iloc[-2]

        stock_details, total_investment, total_current_value = [], 0, 0
        for ticker in tickers:
            amount_invested = amounts[ticker]
            
            last_price = float(last_prices[ticker]) if isinstance(last_prices, pd.Series) else float(last_prices)
            prev_price = float(prev_prices[ticker]) if isinstance(prev_prices, pd.Series) else float(prev_prices)
            
            num_shares = amount_invested / prev_price if prev_price != 0 else 0
            current_value = num_shares * last_price
            daily_pl = current_value - amount_invested
            daily_change_pct = (last_price / prev_price - 1) * 100 if prev_price != 0 else 0

            stock_details.append({ 'ticker': ticker, 'amount': amount_invested, 'current_value': current_value, 'daily_pl': daily_pl, 'daily_change_pct': daily_change_pct })
            total_investment += amount_invested
            total_current_value += current_value
        
        total_daily_pl = total_current_value - total_investment
        total_daily_change_pct = (total_current_value / total_investment - 1) * 100 if total_investment != 0 else 0


        long_term_data = yf.download(tickers, start="2023-01-01", end="2025-06-25", auto_adjust=True)
       
        stock_data_close = long_term_data['Close'].copy()
        stock_data_close.dropna(inplace=True)
        
        if len(stock_data_close) < 10:
             return jsonify({'error': 'Uzun vadeli analiz için yeterli veri yok.'}), 400

        first_ticker_data = stock_data_close[tickers[0]] if len(tickers) > 1 else stock_data_close
        
     
        momentum_values = calculate_momentum(first_ticker_data.values)
        interpolation_results = perform_interpolation(first_ticker_data)
        integral_value = calculate_integral(first_ticker_data)
        
        if len(tickers) > 1:
            daily_returns = stock_data_close.pct_change().dropna()
            optimal_weights, exp_return, exp_volatility, sharpe_ratio = optimize_portfolio(daily_returns)
            mean_returns = daily_returns.mean(); cov_matrix = daily_returns.cov()
            target_weights = solve_for_target_return(mean_returns, cov_matrix, 0.40 / 252)
            solve_time, lu_time = compare_lu_vs_solve(mean_returns, cov_matrix, np.linspace(-0.8, 0.8, 100) / 252)
        else:
            daily_returns = stock_data_close.pct_change().dropna()
            exp_return = float(daily_returns.mean()) * 252 if not daily_returns.empty else 0
            exp_volatility = float(daily_returns.std()) * np.sqrt(252) if not daily_returns.empty else 0
            optimal_weights, sharpe_ratio, target_weights, solve_time, lu_time = ([1.0], 0, [1.0], 0, 0)
        
        S = float(first_ticker_data.iloc[-1])
        implied_vol_numeric = calculate_implied_volatility(S, S * 1.05, 0.25, 0.05, S * 0.1)
        volatility_level = 'normal'
        if not np.isnan(implied_vol_numeric):
            if implied_vol_numeric < 0.20: volatility_level = 'low'
            elif implied_vol_numeric > 0.40: volatility_level = 'high'
            
        t_ode, capital_ode = simulate_investment_growth(10000, 6000, 0.10, 20)
        
       
        fig_momentum = create_momentum_plot(first_ticker_data.index, first_ticker_data, momentum_values, tickers[0])
        fig_interp = create_interpolation_plot(interpolation_results, tickers[0])
        fig_opt = create_optimization_pie_chart(optimal_weights, tickers) if len(tickers) > 1 else None
        fig_ode = create_ode_plot(t_ode, capital_ode, 10000, 20)

      
        return jsonify({
            'total_investment': total_investment, 'total_daily_pl': total_daily_pl, 'total_daily_change_pct': total_daily_change_pct, 'stock_details': stock_details,
            'optimization_plot': fig_to_base64(fig_opt) if fig_opt else None,
            'optimal_weights': {ticker: f'{weight:.2%}' for ticker, weight in zip(tickers, optimal_weights)},
            'expected_return': f'{exp_return:.2%}', 'expected_volatility': f'{exp_volatility:.2%}', 'sharpe_ratio': f'{sharpe_ratio:.2f}',
            'target_return_weights': {ticker: f'{weight:.2%}' for ticker, weight in zip(tickers, target_weights)} if not np.isnan(target_weights).any() else "Hesaplanamadı",
            'lu_solve_time': f'{lu_time:.4f} ms', 'np_solve_time': f'{solve_time:.4f} ms',
            'implied_volatility': f'{implied_vol_numeric:.2%}' if not np.isnan(implied_vol_numeric) else 'Hesaplanamadı', 'volatility_level': volatility_level,
            'integral_value': f'{integral_value:,.2f}',
            'momentum_plot': fig_to_base64(fig_momentum),
            'interpolation_plot': fig_to_base64(fig_interp),
            'ode_plot': fig_to_base64(fig_ode)
        })

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)