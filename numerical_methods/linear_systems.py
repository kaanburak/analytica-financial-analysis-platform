import numpy as np
from scipy import linalg
import time

def solve_for_target_return(mean_returns, cov_matrix, target_return):
    """
    Belirli bir hedef getiriyi sağlayan minimum varyanslı portföyü,
    bir lineer denklem sistemi çözerek bulur.
    """
    num_assets = len(mean_returns)
    
    # Ax = b şeklindeki denklem sistemini kuruyoruz
    # A matrisi
    A = np.zeros((num_assets + 2, num_assets + 2))
    A[:num_assets, :num_assets] = 2 * cov_matrix
    A[num_assets, :num_assets] = mean_returns
    A[:num_assets, num_assets] = mean_returns
    A[num_assets + 1, :num_assets] = 1.0
    A[:num_assets, num_assets + 1] = 1.0
    
    # b vektörü
    b = np.zeros(num_assets + 2)
    b[num_assets] = target_return
    b[num_assets + 1] = 1.0
    
    try:
        # np.linalg.solve ile denklem sistemini çöz
        solution = np.linalg.solve(A, b)
        weights = solution[:num_assets] # Çözümün ilk kısmı bize ağırlıkları verir
        return weights
    except np.linalg.LinAlgError:
        # Eğer sistem çözülemezse (singular matrix)
        return np.full(num_assets, np.nan)


def compare_lu_vs_solve(mean_returns, cov_matrix, target_returns_list):
    """
    Farklı hedef getiriler için lineer sistemi çözerken,
    standart solve ve LU ayrışımı yöntemlerinin performansını karşılaştırır.
    """
    num_assets = len(mean_returns)
    A = np.zeros((num_assets + 2, num_assets + 2))
    A[:num_assets, :num_assets] = 2 * cov_matrix
    A[num_assets, :num_assets] = mean_returns
    A[:num_assets, num_assets] = mean_returns
    A[num_assets + 1, :num_assets] = 1.0
    A[:num_assets, num_assets + 1] = 1.0

    b = np.zeros(num_assets + 2)
    b[num_assets + 1] = 1.0

    # Standart Solve ile zaman ölçümü
    start_time_solve = time.perf_counter()
    for target in target_returns_list:
        b[num_assets] = target
        try:
            np.linalg.solve(A, b)
        except np.linalg.LinAlgError:
            continue
    end_time_solve = time.perf_counter()
    solve_duration = (end_time_solve - start_time_solve) * 1000 # milisaniye

    # LU Ayrışımı ile zaman ölçümü
    start_time_lu = time.perf_counter()
    # Matrisi SADECE BİR KEZ ayrıştır (LU Decomposition)
    lu, piv = linalg.lu_factor(A)
    for target in target_returns_list:
        b[num_assets] = target
        # Hızlı lu_solve ile çöz
        linalg.lu_solve((lu, piv), b)
    end_time_lu = time.perf_counter()
    lu_duration = (end_time_lu - start_time_lu) * 1000 # milisaniye

    return solve_duration, lu_duration