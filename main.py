import pandas as pd
import numpy as np

# 建立模擬資料
np.random.seed(0)

data = {
    "day": np.arange(1, 31),
    "temperature": np.random.normal(100, 5, 30),
    "pressure": np.random.normal(50, 3, 30),
    "yield": np.random.normal(95, 2, 30)
}

df = pd.DataFrame(data)

# 模擬異常
df.loc[15:18, "yield"] -= 10

# SPC 控制圖（Yield）
yield_data = df["yield"]

# 計算平均與標準差
mean = np.mean(yield_data)
std = np.std(yield_data)

# 計算控制界線
UCL = mean + 3 * std
LCL = mean - 3 * std

print("\n=== SPC 控制圖分析 ===")
print(f"Mean: {mean:.2f}")
print(f"UCL: {UCL:.2f}")
print(f"LCL: {LCL:.2f}")

# 找出超出控制範圍的點
out_of_control = df[(df["yield"] > UCL) | (df["yield"] < LCL)]

print("\n=== 超出控制界線的資料 ===")
print(out_of_control)

# 畫圖
import matplotlib.pyplot as plt

plt.figure()

# Yield 曲線
plt.plot(df["day"], yield_data, marker='o', label="Yield")

# 平均線
plt.axhline(mean, linestyle='--', label="Mean")

# 控制界線
plt.axhline(UCL, linestyle='--', label="UCL (+3σ)")
plt.axhline(LCL, linestyle='--', label="LCL (-3σ)")

# 標記異常點
plt.scatter(out_of_control["day"], out_of_control["yield"], label="Out of Control")

plt.xlabel("Day")
plt.ylabel("Yield")
plt.title("SPC Control Chart (Yield)")
plt.legend()

plt.show()