cat > /Users/rashmithareddy/Desktop/revsight-finance-analytics/README.md << 'EOF'
# 💳 RevSight — Personal Finance Analytics Dashboard

A end-to-end personal finance analytics project built with Python, SQL, and Streamlit — analysing 10,000 real-scale transactions to uncover spending patterns, detect anomalies, and visualise financial health.

> Built to demonstrate product analytics and data engineering skills relevant to fintech data science teams.

---

## 🚀 Live Dashboard

![RevSight Dashboard](revsight_dashboard.png)

---

## 📊 Project Overview

| Feature | Detail |
|---------|--------|
| Dataset | 10,000 synthetic transactions (2023–2024) |
| Database | SQLite with complex SQL queries |
| Anomaly Detection | Z-score method (1.5 std dev threshold) |
| Dashboard | Interactive Streamlit app |
| Tech Stack | Python · Pandas · SQL · Matplotlib · Streamlit |

---

## 🔍 Key Findings

- **26 anomalies detected** across 10 spending categories
- **Black Friday spike** identified in November 2023 — Shopping spend hit £18,078 (z-score: 4.33) vs monthly average of ~£7,000
- **Travel** is the highest spend category at £198,537 across 606 transactions
- **Income vs Spend gap**: £983,123 income vs £846,558 total spend — £136,396 saved (13.9% savings rate)

---

## 🛠️ Technical Features

### ETL Pipeline
- Generated 10,000 realistic UK transactions across 10 categories
- Cleaned and transformed raw data using Pandas
- Loaded into normalised SQLite database

### SQL Analytics
- Complex GROUP BY and aggregation queries
- Window functions for trend analysis
- Category-level and monthly breakdowns

### Anomaly Detection
- Applied statistical z-score method per category
- Flagged 26 anomalous months across all spending categories
- Identified Black Friday demand spike (z-score: 4.33)

### Interactive Dashboard
- Real-time filters: category, transaction type, month range
- KPI metrics: total transactions, spend, income, average
- 4 visualisations: category spend, monthly trend, anomaly chart, income vs spend

---

## 📁 Project Structure
