# 📊 Personal Finance Data Pipeline
**An automated Python tool to clean, categorize, and visualize messy financial transaction data.**

---

## 🚀 Overview
Most bank exports come in "messy" formats with inconsistent dates, duplicate entries, and missing categories. This project builds a modular data pipeline using **Pandas** to transform raw CSV data into professional spending insights and visual reports.

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Data Manipulation:** Pandas
* **Visualization:** Matplotlib
* **Formatting:** Datetime (for time-series normalization)

## 📁 Project Structure
```text
finance_tracker/
├── data/               # Raw and processed CSV files
├── src/                
│   ├── processor.py    # Data cleaning & normalization logic
│   └── visualizer.py   # Matplotlib visualization scripts
├── reports/            # Generated charts (PNG/PDF)
├── main.py             # Script entry point
└── requirements.txt    # Project dependencies