import numpy as np
import sys

# 強制 stdout 使用 UTF-8
sys.stdout.reconfigure(encoding='utf-8')

# 係數矩陣 A
A = np.array([
    [ 6, -2, -9,  8, -3],
    [ 1,  8, -6, -4, -7],
    [-3,  9,  9,  7,  1],
    [-2,  7,  2, -6,  6],
    [ 5,  8,  7,  8, -4]
], dtype=float)

# 常數向量 b
b = np.array([-16, -96, 127, 41, 84], dtype=float)

# 計算 A 的反矩陣
A_inv = np.linalg.inv(A)

# 求解 X = A_inv @ b
X = A_inv @ b

print("【係數矩陣 A】:")
print(A)
print("\n【常數向量 b】:")
print(b)
print("\n【A 的反矩陣 A_inv】:")
print(A_inv)
print("\n【求解結果 (A, B, C, D, E)】:")
variables = ['A', 'B', 'C', 'D', 'E']
for val, var in zip(X, variables):
    print(f"{var} = {val:.4f}")

# 驗證 AX 是否接近 b
verify_b = A @ X
print("\n【驗證 AX 結果】:")
print(verify_b)
print("是否與 b 相同:", np.allclose(verify_b, b))
