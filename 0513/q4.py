import numpy as np
import matplotlib.pyplot as plt
import sys

# 強制 stdout 使用 UTF-8
sys.stdout.reconfigure(encoding='utf-8')

# 原始資料
x_str = """45,33,45,13,34,50,2,25,46,0,7,47,13,24,18,50,23,39,9,25,50,19,6,9,47,34,40,32,37,8,11,23,
     21,14,47,32,19,19,11,7,28,22,7,38,18,34,7,42,8,45,27,28,21,10,13,12,11,6,24,27,37,14,16,32,
	 42,12,46,11,20,45,38,28,49,19,22,30,42,35,45,0,29,33,22,33,13,42,45,44,33,15,19,44,35,16,18,
	 41,23,35,17,19"""

y1_str = """22,16,26,17,12,37,0,10,30,5,9,22,4,5,7,36,23,13,15,8,30,8,4,1,28,17,21,20,20,5,2,17,14,7,
     29,11,14,9,16,8,23,9,-1,11,15,14,-1,15,2,22,22,21,5,12,3,1,16,-1,15,6,22,1,15,23,34,1,24,0,
	 6,29,30,8,33,17,9,17,15,27,18,5,17,19,13,24,13,18,28,24,24,-1,4,33,14,0,15,30,5,22,8,2"""

y2_str = """74,48,80,29,66,94,-1,42,79,8,11,89,20,41,31,89,47,63,7,45,91,32,20,5,80,50,70,65,71,22,27,
     40,45,145,84,59,32,22,16,14,55,36,7,56,27,64,14,79,8,83,50,47,40,8,17,13,13,3,46,55,62,34,26,
	 60,63,12,69,27,27,85,57,57,92,42,30,51,79,60,70,2,40,64,31,61,24,72,86,83,51,35,33,73,56,20,
	 29,79,31,60,33,27"""

def parse_str(s):
    cleaned = s.replace('\n', ',').replace('\t', ',').replace(' ', '')
    return np.array([int(v) for v in cleaned.split(',') if v != ''])

x = parse_str(x_str)
y1 = parse_str(y1_str)
y2 = parse_str(y2_str)

# 1. 繪製散佈圖
plt.figure(figsize=(8, 8))
plt.scatter(x, y1, color='red', label='y1', alpha=0.7, edgecolors='k')
plt.scatter(x, y2, color='blue', label='y2', alpha=0.7, edgecolors='k')
plt.axis('equal')  # 讓座標軸長度比例為 1:1
plt.xlabel('x')
plt.ylabel('y')
plt.title('Scatter Plot of y1 and y2 against x')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)

# 儲存圖片
image_path = '0513/q4_scatter.png'
plt.savefig(image_path, dpi=300, bbox_inches='tight')
plt.close()

# 2. 計算 y1 與 y2 的相關係數
def Sxy_numpy(arr1, arr2):
    n = len(arr1)
    mean1 = np.sum(arr1) / n
    mean2 = np.sum(arr2) / n
    diff_stack = np.array([arr1 - mean1, arr2 - mean2])
    prod_term = np.prod(diff_stack, axis=0)
    return np.sum(prod_term) / (n - 1)

def corr_numpy(arr1, arr2):
    s_12 = Sxy_numpy(arr1, arr2)
    s_11 = Sxy_numpy(arr1, arr1)
    s_22 = Sxy_numpy(arr2, arr2)
    return s_12 / np.sqrt(s_11 * s_22)

r_val = corr_numpy(y1, y2)

print("=== 題目 4 執行結果 ===")
print(f"y1 與 y2 的相關係數 r = {r_val:.4f}")
print(f"散佈圖已成功繪製並儲存至: {image_path}")
