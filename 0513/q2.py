import numpy as np
import sys

# 強制 stdout 使用 UTF-8
sys.stdout.reconfigure(encoding='utf-8')

# 原始資料
x_data = [1, 2, 3, 4, 5, 6, 7]
y_data = [1, 3, 6, 5, 8, 10, 9]

# --- 1. Python List 形式實作 ---
def mean_list(lst):
    return sum(lst) / len(lst)

def Sxy_list(x, y):
    n = len(x)
    mx = mean_list(x)
    my = mean_list(y)
    # 樣本共變異數 (分母使用 n - 1，若用 n 也可，因為相關係數計算時分母會消掉)
    return sum((x[i] - mx) * (y[i] - my) for i in range(n)) / (n - 1)

def corr_list(x, y):
    sxy = Sxy_list(x, y)
    sxx = Sxy_list(x, x)
    syy = Sxy_list(y, y)
    return sxy / ((sxx * syy) ** 0.5)

# --- 2. NumPy 形式實作 ---
def Sxy_numpy(x, y):
    x_arr = np.array(x)
    y_arr = np.array(y)
    n = len(x_arr)
    # 計算平均值
    mx = np.sum(x_arr) / n
    my = np.sum(y_arr) / n
    # 使用 np.sum 與 np.prod 來計算
    # 這裡將 (x - mx) 與 (y - my) 疊加，並用 np.prod(..., axis=0) 做對應乘積
    diff_stack = np.array([x_arr - mx, y_arr - my])
    prod_term = np.prod(diff_stack, axis=0)
    cov = np.sum(prod_term) / (n - 1)
    return cov

def corr_numpy(x, y):
    sxy = Sxy_numpy(x, y)
    sxx = Sxy_numpy(x, x)
    syy = Sxy_numpy(y, y)
    return sxy / np.sqrt(sxx * syy)

# --- 執行與驗證 ---
r_list = corr_list(x_data, y_data)
r_numpy = corr_numpy(x_data, y_data)

# 計算 numpy.corrcoef() 作為對照組以確認正確性
numpy_corrcoef_val = np.corrcoef(x_data, y_data)[0, 1]

print("=== 題目 2 執行結果 ===")
print(f"資料 x: {x_data}")
print(f"資料 y: {y_data}")
print(f"\n【Python List 實作】")
print(f"Sxy(x, y) 共變異數 = {Sxy_list(x_data, y_data):.4f}")
print(f"相關係數 r = {r_list:.4f}")

print(f"\n【NumPy 實作 (使用 sum, prod)】")
print(f"Sxy(x, y) 共變異數 = {Sxy_numpy(x_data, y_data):.4f}")
print(f"相關係數 r = {r_numpy:.4f}")

print(f"\n【對照組 (numpy.corrcoef)】")
print(f"r = {numpy_corrcoef_val:.4f}")

print(f"\n兩者結果是否一致: {np.isclose(r_list, r_numpy)}")
