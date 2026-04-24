import numpy as np

def calculate_momentum(price_series):
    """
    Verilen bir fiyat serisinin sayısal türevini (momentumunu) hesaplar.
    """

    return np.gradient(price_series.flatten()) 