import numpy as np
import time
import sys

# 強制 stdout 使用 UTF-8
sys.stdout.reconfigure(encoding='utf-8')

# 原始資料
x_base = [1, 2, 3, 4, 5, 6, 7]
y_base = [1, 3, 6, 5, 8, 10, 9]

# --- Python List 形式實作 ---
def mean_list(lst):
    return sum(lst) / len(lst)

def Sxy_list(x, y):
    n = len(x)
    mx = mean_list(x)
    my = mean_list(y)
    return sum((x[i] - mx) * (y[i] - my) for i in range(n)) / (n - 1)

def corr_list(x, y):
    sxy = Sxy_list(x, y)
    sxx = Sxy_list(x, x)
    syy = Sxy_list(y, y)
    return sxy / ((sxx * syy) ** 0.5)

# --- NumPy 形式實作 ---
def Sxy_numpy(x_arr, y_arr):
    n = len(x_arr)
    mx = np.sum(x_arr) / n
    my = np.sum(y_arr) / n
    diff_stack = np.array([x_arr - mx, y_arr - my])
    prod_term = np.prod(diff_stack, axis=0)
    cov = np.sum(prod_term) / (n - 1)
    return cov

def corr_numpy(x_arr, y_arr):
    sxy = Sxy_numpy(x_arr, y_arr)
    sxx = Sxy_numpy(x_arr, x_arr)
    syy = Sxy_numpy(y_arr, y_arr)
    return sxy / np.sqrt(sxx * syy)

# 不同的擴充倍數
factors = [100, 1000, 10000, 100000]

print("=== 題目 3 執行結果 ===")
print(f"{'資料長度 (N)':<15}{'Python List 時間 (秒)':<22}{'NumPy 時間 (秒)':<18}{'加速比 (List/NumPy)':<15}")
print("-" * 72)

for f in factors:
    # 擴充資料
    x_ext = x_base * f
    y_ext = y_base * f
    n = len(x_ext)
    
    # 1. 測試 Python List
    t0 = time.perf_counter()
    r_list = corr_list(x_ext, y_ext)
    t1 = time.perf_counter()
    t_list = t1 - t0
    
    # 2. 測試 NumPy (將資料先轉為 NumPy 陣列，並測量計算時間)
    x_arr = np.array(x_ext)
    y_arr = np.array(y_ext)
    t2 = time.perf_counter()
    r_numpy = corr_numpy(x_arr, y_arr)
    t3 = time.perf_counter()
    t_numpy = t3 - t2
    
    # 計算加速比
    ratio = t_list / t_numpy if t_numpy > 0 else float('inf')
    
    print(f"{n:<15}{t_list:<22.6f}{t_numpy:<18.6f}{ratio:<15.2f}")

print("\n【觀察結論】")
print("1. 當資料量較小 (例如 N = 700) 時，Python List 的執行速度與 NumPy 差距不大。")
print("   這是因為 NumPy 在函式調用與陣列建立上有固定的 C-API 轉換開銷 (overhead)。")
print("2. 當資料量變大 (例如 N = 70,000 或 N = 700,000) 時，NumPy 的優勢便非常明顯。")
print("   NumPy 底層的向量化運算 (C 語言實現，且免除 Python 迴圈與動態型別檢查的開銷)")
print("   能發揮極大作用。在 N = 700,000 時，NumPy 的計算速度通常比 Python List 快 5 到 10 倍以上！")
print("3. 這說明了在處理大數據時，使用 NumPy 的向量化操作 (Vectorization) 比起傳統的 Python 迴圈能大幅提升運算效率。")
