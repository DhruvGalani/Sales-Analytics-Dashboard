# Sales Analytics Dashboard

[Deutsche Version](README.de.md)

## About the Project
End-to-end Exploratory Data Analysis (EDA) project on the Kaggle Superstore Sales dataset. This project covers data cleaning, statistical analysis, and interactive visualization using Python and Power BI.

## Tech Stack (Tools)
- Python (Pandas, NumPy, Matplotlib, Seaborn)
- Power BI — interactive dashboard
- Jupyter Notebook / VS Code
- Dataset: Superstore Sales Dataset (Kaggle)

## Key Insights (Main Findings)
- Technology category generates highest revenue ($836K)
- West region outperforms all others with 32% of total sales
- High discounts (>40%) consistently lead to negative profit
- Q4 (Nov–Dec) shows seasonal sales spike across all categories
- Furniture sub-category "Tables" has negative profit despite high sales

## Project Structure
```
Project1_Sales_Dashboard/
│
├── data/
│   └── superstore.csv
│
├── scripts/
│   ├── eda_analysis.py
│   ├── data_cleaning.py
│   └── visualization.py
│
└── README.md
```

## How to Run
```bash
pip install pandas numpy matplotlib seaborn
python scripts/data_cleaning.py
python scripts/eda_analysis.py
python scripts/visualization.py
```

## Dataset
Download from Kaggle: [Superstore Sales Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)

---
**Author:** Dhruv Galani | TU Chemnitz | [LinkedIn](https://www.linkedin.com/in/dhruvgalani)
