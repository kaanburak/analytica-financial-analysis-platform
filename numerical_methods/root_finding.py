import numpy as np
from scipy.stats import norm
from scipy.optimize import newton


def black_scholes(S, K, T, r, sigma):
    """
    S: Hisse fiyatı
    K: Kullanım (Strike) fiyatı
    T: Vadeye kalan süre (yıl olarak)
    r: Risksiz faiz oranı
    sigma: Oynaklık (Volatility)
    """
    d1 = (np.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    call_price = (S * norm.cdf(d1, 0.0, 1.0) - K * np.exp(-r * T) * norm.cdf(d2, 0.0, 1.0))
    return call_price


def calculate_implied_volatility(S, K, T, r, market_price):
    """
    Newton-Raphson metodunu kullanarak zımni oynaklık.
    f(sigma) = black_scholes(sigma) - market_price = 0 denkleminin kökü.
    """
    
    objective_function = lambda sigma: black_scholes(S, K, T, r, sigma) - market_price

    try:
     
        implied_vol = newton(objective_function, x0=0.2, tol=1e-5, maxiter=100)
    except RuntimeError:
        
        implied_vol = np.nan 

    return implied_vol