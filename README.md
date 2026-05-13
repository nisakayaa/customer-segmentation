# 🎯 Customer Segmentation with RFM Analysis

Customer segmentation using **RFM (Recency, Frequency, Monetary)** analysis and K-Means clustering to identify high-value customer groups for targeted marketing.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.3+-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🎯 Project Overview

Not all customers are equal. This project segments customers based on their purchasing behavior to enable:
- 🎯 **Targeted marketing campaigns**
- 💰 **VIP customer identification**
- 📉 **Churn risk detection**
- 📈 **Customer Lifetime Value optimization**

## 📊 RFM Methodology

| Metric | Definition | Business Meaning |
|--------|-----------|------------------|
| **R**ecency | Days since last purchase | Engagement level |
| **F**requency | Number of purchases | Loyalty |
| **M**onetary | Total amount spent | Value |

Each customer gets a score from 1–5 on each dimension, then they're grouped into segments.

## 🏆 Customer Segments

| Segment | RFM Score | Strategy |
|---------|-----------|----------|
| 🌟 Champions | 4-5 / 4-5 / 4-5 | Reward, upsell premium products |
| 💎 Loyal | 3-5 / 3-5 / 3-5 | Engage with new products |
| 🌱 Potential Loyalists | 3-5 / 1-3 / 1-3 | Nurture with offers |
| ⚠️ At Risk | 1-2 / 2-5 / 2-5 | Win-back campaigns |
| 💤 Hibernating | 1-2 / 1-2 / 1-2 | Reactivation or sunset |

## 📁 Project Structure

```
customer-segmentation/
├── data/
│   └── transactions.csv
├── notebooks/
│   └── rfm_analysis.ipynb
├── src/
│   ├── rfm.py
│   ├── clustering.py
│   └── generate_data.py
├── outputs/
├── images/
├── requirements.txt
└── README.md
```

## 🛠️ Tech Stack

- **Pandas** – Data wrangling
- **NumPy** – Numerical operations
- **Scikit-learn** – K-Means clustering, scaling
- **Matplotlib / Seaborn** – Visualization

## 🚀 Quick Start

```bash
git clone https://github.com/yourusername/customer-segmentation.git
cd customer-segmentation
pip install -r requirements.txt
python src/generate_data.py
python src/rfm.py
```

## 📈 Key Results

- **5 distinct customer segments** identified via K-Means (k=5 via elbow method)
- **Top 20% of customers** drive **~65% of revenue** (Pareto principle confirmed)
- **At-Risk segment** identified for win-back campaign targeting

## 📝 License

[MIT](LICENSE)

## 👤 Author

**Your Name** – [GitHub](https://github.com/yourusername)
