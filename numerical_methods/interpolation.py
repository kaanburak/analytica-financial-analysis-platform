import numpy as np
from scipy.interpolate import interp1d

def perform_interpolation(price_series):
    """
    Verilen bir fiyat serisi üzerinde doğrusal ve kübik interpolasyon yapar.
    """
    
    clean_prices = price_series.reset_index(drop=True)
    
  
    sparse_series = clean_prices.iloc[::5]
    
    sparse_days = sparse_series.index.values
    sparse_prices = sparse_series.values.flatten()

    full_days_range = clean_prices.index.values

   
    linear_interp = interp1d(sparse_days, sparse_prices, kind='linear', fill_value="extrapolate")
    cubic_interp = interp1d(sparse_days, sparse_prices, kind='cubic', fill_value="extrapolate")


    linear_predicted = linear_interp(full_days_range)
    cubic_predicted = cubic_interp(full_days_range)

    
    return {
        'original_prices': clean_prices,
        'sparse_days': sparse_days,
        'sparse_prices': sparse_prices,
        'linear_predicted': linear_predicted,
        'cubic_predicted': cubic_predicted,
        'days_range': full_days_range
    }