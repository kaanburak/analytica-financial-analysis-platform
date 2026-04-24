from scipy import integrate
import numpy as np

def calculate_integral(price_series):
    """
    Verilen bir fiyat serisinin altındaki alanı (integrali)
    Trapez Kuralı kullanarak hesaplar.
    """
    time_points = np.arange(len(price_series))
    

    prices = price_series.values.flatten()
    
    integral_value = integrate.trapezoid(prices, time_points)
    
    return integral_value