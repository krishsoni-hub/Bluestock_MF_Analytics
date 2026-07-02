import pandas as pd
import os

raw_dir = os.path.join("data", "raw")

files = [
    "01_fund_master.csv", "02_nav_history.csv", "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv", "05_category_inflows.csv", "06_industry_folio_count.csv",
    "07_scheme_performance.csv", "08_investor_transactions.csv", "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv"
]

print("=== STARTING DATA INGESTION ===")

for file_name in files:
    file_path = os.path.join(raw_dir, file_name)
    print("\n" + "="*40)
    print(f"Reading File: {file_name}")
    print("="*40)
    
    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        print(f"1. Shape (Rows, Columns): {df.shape}")
        print("\n2. Data Types:")
        print(df.dtypes)
        print("\n3. Head (First 3 Rows):")
        print(df.head(3))
    else:
        print(f"ERROR: {file_name} aapke data/raw folder me nahi mili!")

print("\n=== DATA INGESTION COMPLETE ===")


import pandas as pd
import os

# Paths set karein
raw_dir = os.path.join("data", "raw")
master_path = os.path.join(raw_dir, "01_fund_master.csv")
nav_path = os.path.join(raw_dir, "02_nav_history.csv")

print("=== STARTING DATA QUALITY VALIDATION ===")

if os.path.exists(master_path) and os.path.exists(nav_path):
    # Files load karein
    df_master = pd.read_csv(master_path)
    df_nav = pd.read_csv(nav_path)
    
    # 1. Unique values print karna (Fund Houses, Categories, etc.)
    print("\n--- Exploration: Fund Master Unique Values ---")
    # Note: Agar aapki file me column ke naam thode alag hain (jaise capital letters), toh unhe sahi kar lena
    for col in ['fund_house', 'category', 'sub_category', 'risk_grade']:
        if col in df_master.columns:
            print(f"\nUnique {col}s (Total: {df_master[col].nunique()}):")
            print(df_master[col].unique()[:5], "...and more") # Sirf pehle 5 print kar rahe hain shortcut me
        else:
            print(f"\nColumn '{col}' nahi mila. Available columns: {list(df_master.columns)}")

    # 2. AMFI Codes Validation (Cross-check)
    print("\n--- Validation: AMFI Codes Match Check ---")
    
    # Maan ke chal rahe hain ki master me 'scheme_code' ya 'amfi_code' naam hoga
    # Aur nav history me bhi wahi code hoga. Chalo check karte hain:
    master_code_col = 'scheme_code' if 'scheme_code' in df_master.columns else df_master.columns[0]
    nav_code_col = 'scheme_code' if 'scheme_code' in df_nav.columns else df_nav.columns[0]
    
    master_codes = set(df_master[master_code_col].dropna().unique())
    nav_codes = set(df_nav[nav_code_col].dropna().unique())
    
    # Check: Kya master ke saare codes nav_history me hain?
    missing_in_nav = master_codes - nav_codes
    
    print(f"Total Unique Codes in Fund Master: {len(master_codes)}")
    print(f"Total Unique Codes in NAV History: {len(nav_codes)}")
    
    if len(missing_in_nav) == 0:
        print("Success: Saare AMFI codes nav_history me maujood hain!")
    else:
        print(f"Alert: {len(missing_in_nav)} codes fund_master me hain par nav_history me MISSING hain!")
        print(f"Missing codes sample: {list(missing_in_nav)[:5]}")

else:
    print("Error: 01_fund_master.csv ya 02_nav_history.csv me se koi file nahi mili!")

print("\n=== VALIDATION COMPLETE ===")