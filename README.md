# Bluestock Mutual Fund Analytics Ingestion & Processing Pipeline

A robust Data Engineering pipeline built during the Bluestock Fintech Internship. This project demonstrates end-to-end data ingestion, live API integration, data cleaning, star schema database design, and analytical SQL querying using Python, Pandas, and SQLite.

---

## 📂 Project Structure

```text
Bluestock Internship/
│
├── dashboard/              # BI dashboards and visualization files
├── data/
│   ├── raw/                # Ingested 10 core CSVs & 6 live API CSVs
│   └── processed/          # 10 clean, standardized CSV files
├── notebooks/              # Jupyter Notebooks for exploration
├── reports/                # Data Quality and analytical summaries
│   └── data_quality_summary.txt
├── sql/                    # Core database script files
│
├── data_ingestion.py       # Validates and inspects core datasets
├── live_nav_fetch.py       # Fetches live NAV values from API loop
├── data_cleaning.py        # Cleans, standardizes, and cross-validates data
├── db_loader.py            # Star schema mapper & SQLite loader script
├── schema.sql              # Database DDL schema layout code
├── queries.sql             # 10 production analytical queries
├── data_dictionary.md      # Comprehensive metadata and documentation
└── requirements.txt        # Tracked python project dependencies
