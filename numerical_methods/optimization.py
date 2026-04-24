import numpy as np
from scipy.optimize import minimize

def calculate_portfolio_performance(weights, mean_returns, cov_matrix):
    """Verilen ağırlıklara göre portföy performansını hesaplar."""
    portfolio_return = np.sum(mean_returns * weights) * 252  
    portfolio_std_dev = np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights))) * np.sqrt(252) 
    return portfolio_return, portfolio_std_dev

def negative_sharpe_ratio(weights, mean_returns, cov_matrix, risk_free_rate=0.02):
    """Minimize edilecek olan negatif Sharpe Oranı'nı hesaplar."""
    p_return, p_std_dev = calculate_portfolio_performance(weights, mean_returns, cov_matrix)
    return -(p_return - risk_free_rate) / p_std_dev

def optimize_portfolio(returns):
    """
    Sharpe Oranı'nı maksimize eden optimal portföy ağırlıklarını bulur.
    scipy.optimize.minimize fonksiyonunu kullanır.
    """
    num_assets = len(returns.columns)
    mean_returns = returns.mean()
    cov_matrix = returns.cov()
   
    constraints = ({'type': 'eq', 'fun': lambda weights: np.sum(weights) - 1})
  
    bounds = tuple((0, 1) for asset in range(num_assets))
    
  
    initial_weights = num_assets * [1. / num_assets,]

   
    result = minimize(negative_sharpe_ratio, initial_weights, args=(mean_returns, cov_matrix),
                      method='SLSQP', bounds=bounds, constraints=constraints)
    
    optimal_weights = result.x
    optimal_return, optimal_volatility = calculate_portfolio_performance(optimal_weights, mean_returns, cov_matrix)
    max_sharpe_ratio = -result.fun

    return optimal_weights, optimal_return, optimal_volatility, max_sharpe_ratio