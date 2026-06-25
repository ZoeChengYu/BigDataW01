import numpy as np
import sys
sys.stdout.reconfigure(encoding='utf-8')

# 用串列存矩陣元素
A_list = [1, 2, 3, 4, 5, 6, 7, 8]

# 轉成 numpy 陣列，並 reshape 成欄向量 (8x1)
A = np.array(A_list).reshape(8, 1)

# B 為 A 的轉置 → 列向量 (1x8)
B = A.T

print("矩陣 A (8x1)：")
print(A)
print(f"\n矩陣 B = A 的轉置 (1x8)：")
print(B)

# 計算 AB：(8x1) @ (1x8) = (8x8)
AB = A @ B
print(f"\n矩陣 AB = A @ B  (shape: {AB.shape})：")
print(AB)

# 計算 BA：(1x8) @ (8x1) = (1x1)
BA = B @ A
print(f"\n矩陣 BA = B @ A  (shape: {BA.shape})：")
print(BA)
