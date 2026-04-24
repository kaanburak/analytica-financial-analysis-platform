import numpy as np
from scipy.integrate import odeint

def investment_model(y, t, r, P):
    """
    Adi Diferansiyel Denklem modelimiz.
    dy/dt = r*y + P
    y: anapara
    t: zaman
    r: faiz oranı
    P: yıllık ekleme miktarı
    """
    dydt = r * y + P
    return dydt

def simulate_investment_growth(initial_capital, annual_contribution, interest_rate, years=20):
    """
    Verilen parametrelerle yatırım büyümesini simüle eder.
    odeint fonksiyonunu kullanarak diferansiyel denklemi çözer.
    """
    # Zaman aralığı 
    t = np.linspace(0, years, 100) 
    # ODE çözücüsünü çağır
    solution = odeint(investment_model, initial_capital, t, args=(interest_rate, annual_contribution))
    
    # Zaman ve karşılık gelen anapara değerlerini döndür
    return t, solution