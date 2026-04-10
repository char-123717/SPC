# SPC 製程控制圖分析專案（Statistical Process Control）

## 📌 專案簡介
本專案模擬半導體製程中的良率監控情境，透過統計製程控制（SPC）方法分析製程數據，建立控制圖（Control Chart）以判斷製程是否穩定，並自動識別異常點（Out of Control）。

---

## 核心公式（一定要懂🔥）

$$UCL = \mu + 3\sigma$$
$$LCL = \mu - 3\sigma$$

👉 超出範圍 = 製程異常

---

## 🎯 專案目標
- 監控製程良率（Yield）變化趨勢  
- 建立 SPC 控制圖（Mean / UCL / LCL）  
- 偵測超出控制界線的異常數據  
- 提供製程穩定性分析與改善方向  

---

## 🧪 功能特色
- 📊 良率趨勢分析  
- 📈 SPC 控制圖（平均線、上/下控制界線）  
- 🔍 自動偵測異常點（超出 ±3σ）  
- ⚙️ 模擬製程數據（含異常情境）  

---

## 🛠️ 技術架構（Tech Stack）
- **程式語言：** Python  
- **資料分析：** Pandas、NumPy  
- **資料視覺化：** Matplotlib  
- **統計方法：** SPC（Statistical Process Control）  

---

## 🧠 核心概念
- 製程平均值（Mean）  
- 標準差（Standard Deviation）  
- 上控制界線（UCL = μ + 3σ）  
- 下控制界線（LCL = μ - 3σ）  

---

## 1️⃣ 安裝套件

```bash
pip install pandas numpy matplotlib
```

## 📊 執行結果

![SPC](SPC.png)

```text
=== SPC 控制圖分析 ===
Mean: 93.40
UCL: 106.02
LCL: 80.78

=== 超出控制界線的資料 ===
Empty DataFrame
Columns: [day, temperature, pressure, yield]
```

- 顯示製程良率趨勢圖  
- 顯示 SPC 控制圖（Mean / UCL / LCL）  
- 標記超出控制範圍的異常點  
- 輸出異常數據資訊  

---

## 🧠 專案學習重點
- 理解統計製程控制（SPC）原理  
- 應用數據分析監控製程穩定性  
- 進行異常偵測與問題分析  
- 建立工程化的數據思維  

---

## 🚀 未來優化方向
- 結合機器學習進行異常預測  
- 建立即時監控系統（Dashboard）  
- 整合更多製程參數（溫度、壓力等）  
- 自動化異常警報系統  
