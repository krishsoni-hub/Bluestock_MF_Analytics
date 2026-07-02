# Bluestock Mutual Fund Capstone Analytics Pipeline

An end-to-end Data Engineering and Quantitative Analytics pipeline modeling performance logs across 40 distinct mutual fund schemes (2022-2026).

---

## 📂 Industry Standard Directory Structure

```text
bluestock_mf_capstone/
├── data/
│   ├── raw/                # Original downloaded dataset logs
│   ├── processed/          # Cleaned, merged, and filled data layers
│   └── db/                 # Embedded bluestock_mf.db (SQLite Instance)
├── notebooks/
│   ├── 01_data_ingestion.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_eda_analysis.ipynb
│   ├── 04_performance_analytics.ipynb
│   └── 05_advanced_analytics.ipynb
├── scripts/
│   ├── etl_pipeline.py
│   ├── live_nav_fetch.py
│   ├── compute_metrics.py
│   └── recommender.py     # Algorithmic fund recommender script
├── sql/
│   ├── schema.sql          # Cleaned database DDL schemas
│   └── queries.sql         # Relational analytical queries
├── dashboard/
│   └── bluestock_mf.pbix   # 4-page interactive Power BI tracking matrix
├── reports/
│   ├── Final_Report.pdf    # Complete documentation export
│   └── Presentation.pptx   # Core findings review deck
└── README.md