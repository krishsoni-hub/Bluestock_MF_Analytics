import pandas as pd
import os

raw_dir = os.path.join("data", "raw")
processed_dir = os.path.join("data", "processed")
os.makedirs(processed_dir, exist_ok=True)

print("=== STARTING DATA CLEANING ===")

# --- 1. Clean 02_nav_history.csv ---
print("Cleaning nav_history...")
nav_df = pd.read_csv(os.path.join(raw_dir, "02_nav_history.csv"))

# Parse dates to datetime
nav_df['date'] = pd.to_datetime(nav_df['date'])

# Drop duplicates & sort
nav_df = nav_df.drop_duplicates()
nav_df = nav_df.sort_values(by=['amfi_code', 'date'])

# Forward-fill missing NAV for holidays/weekends group by amfi_code
nav_df['nav'] = nav_df.groupby('amfi_code')['nav'].ffill()

# Validate NAV > 0
nav_df = nav_df[nav_df['nav'] > 0]

nav_df.to_csv(os.path.join(processed_dir, "02_nav_history.csv"), index=False)


# --- 2. Clean 08_investor_transactions.csv ---
print("Cleaning investor_transactions...")
tx_df = pd.read_csv(os.path.join(raw_dir, "08_investor_transactions.csv"))

# Fix date format
tx_df['transaction_date'] = pd.to_datetime(tx_df['transaction_date'])

# Standardise transaction_type (SIP/Lumpsum/Redemption)
tx_df['transaction_type'] = tx_df['transaction_type'].str.strip().str.capitalize()

# Validate amount > 0
tx_df = tx_df[tx_df['amount_inr'] > 0]

# Check KYC status (just strip spaces if any)
tx_df['kyc_status'] = tx_df['kyc_status'].str.strip()

tx_df.to_csv(os.path.join(processed_dir, "08_investor_transactions.csv"), index=False)


# --- 3. Clean 07_scheme_performance.csv ---
print("Cleaning scheme_performance...")
perf_df = pd.read_csv(os.path.join(raw_dir, "07_scheme_performance.csv"))

# Ensure returns are numeric, convert errors to NaN
return_cols = ['return_1yr_pct', 'return_3yr_pct', 'return_5yr_pct']
for col in return_cols:
    if col in perf_df.columns:
        perf_df[col] = pd.to_numeric(perf_df[col], errors='coerce')

# Check expense_ratio range (0.1% - 2.5%) -> Flag anomalies
perf_df['expense_anomaly'] = perf_df['expense_ratio_pct'].apply(lambda x: 1 if x < 0.1 or x > 2.5 else 0)

perf_df.to_csv(os.path.join(processed_dir, "07_scheme_performance.csv"), index=False)


other_files = [
    "01_fund_master.csv", "03_aum_by_fund_house.csv", "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv", "06_industry_folio_count.csv", "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv"
]
for f in other_files:
    src = os.path.join(raw_dir, f)
    if os.path.exists(src):
        df = pd.read_csv(src)
        df.to_csv(os.path.join(processed_dir, f), index=False)

print("=== DATA CLEANING COMPLETE (10 Files Saved) ===")