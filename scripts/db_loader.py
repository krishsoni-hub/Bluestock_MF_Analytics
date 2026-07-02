import pandas as pd
from sqlalchemy import create_engine, text  
import os

processed_dir = os.path.join("data", "processed")
db_path = "bluestock_mf.db"

# SQLAlchemy engine for SQLite
engine = create_engine(f"sqlite:///{db_path}")

print("=== STARTING DATABASE LOADING ===")

# Map files to table names according to Star Schema
files_to_tables = {
    "01_fund_master.csv": "dim_fund",
    "02_nav_history.csv": "fact_nav",
    "03_aum_by_fund_house.csv": "fact_aum",
    "07_scheme_performance.csv": "fact_performance",
    "08_investor_transactions.csv": "fact_transactions"
}

# Load main tables and verify row counts
for file_name, table_name in files_to_tables.items():
    file_path = os.path.join(processed_dir, file_name)
    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        
        # Load into SQLite
        df.to_sql(table_name, engine, if_exists='replace', index=False)
        
        # Verify row counts using text() function
        with engine.connect() as conn:
            # Query ko text() ke andar wrap kiya taaki error na aaye
            query = text(f"SELECT COUNT(*) FROM {table_name}")
            res = conn.execute(query).fetchone()[0]
            print(f"Table '{table_name}': CSV rows = {len(df)} | DB rows = {res} -> {'MATCH' if len(df)==res else 'MISMATCH'}")

# Dim Date table dynamic bana dete hain with text() validation
print("\nCreating dim_date...")
with engine.connect() as conn:
    # Pehle purani dim_date table drop kar dete hain agar bani ho toh
    conn.execute(text("DROP TABLE IF EXISTS dim_date;"))
    
    # Nayi dim_date table create karna
    conn.execute(text("""
    CREATE TABLE dim_date AS 
    SELECT DISTINCT date as date_id, 
           strftime('%Y', date) as year, 
           strftime('%m', date) as month, 
           strftime('%d', date) as day
    FROM fact_nav;
    """))
    conn.commit()  
    print("Table 'dim_date' created successfully.")

print("=== DATABASE LOADING COMPLETE ===")