import pandas as pd
import numpy as np
import os

def run_recommender():
    print("\n=========================================")
    print("💎 BLUESTOCK MUTUAL FUND RECOMMENDER v1.0 💎")
    print("=========================================\n")
    
    # Input boundary configuration
    risk_appetite = input("Enter your Risk Appetite (Low / Moderate / High): ").strip().capitalize()
    if risk_appetite not in ['Low', 'Moderate', 'High']:
        print("❌ Invalid input! Please choose from Low, Moderate, or High.")
        return

    # Simulation paths (Fallback adjustments if running outside notebook framework)
    data_dir = os.path.join("data", "processed")
    if not os.path.exists(data_dir):
        data_dir = os.path.join("..", "data", "processed")

    try:
        # Load datasets
        fund_df = pd.read_csv(os.path.join(data_dir, "01_fund_master.csv"))
        perf_df = pd.read_csv(os.path.join(data_dir, "07_scheme_performance.csv"))
        nav_df = pd.read_csv(os.path.join(data_dir, "02_nav_history.csv"))
        
        # Calculate dynamic Sharpe ratio baseline for rating matrix
        nav_df['daily_return'] = nav_df.groupby('amfi_code')['nav'].pct_change()
        returns_pivot = nav_df.pivot(index='date', columns='amfi_code', values='daily_return')
        
        # Calculate overall annualized Sharpe ratio
        sharpe_series = (returns_pivot.mean() / returns_pivot.std()) * np.sqrt(252)
        sharpe_df = sharpe_series.reset_index()
        sharpe_df.columns = ['amfi_code', 'Sharpe_Ratio']

        # Core mapping alignment layer
        # Note: In user context summary, risk classification maps via risk_category
        risk_map = {'Low': 'Low', 'Moderate': 'Moderate', 'High': 'High'}
        target_risk = risk_map[risk_appetite]

        # Merge datasets for evaluation
        merged_df = pd.merge(fund_df, sharpe_df, on='amfi_code')
        merged_df = pd.merge(merged_df, perf_df, on='amfi_code')

        # Filter based on risk category profile
        filtered = merged_df[merged_df['risk_category'].str.capitalize() == target_risk]

        # Fetch top 3 funds ranked by highest Sharpe Ratio stability
        recommendations = filtered.sort_values(by='Sharpe_Ratio', ascending=False).head(3)

        if recommendations.empty:
            print(f"ℹ️ No explicit recommendations found for category alignment: '{target_risk}'")
        else:
            print(f"\n🚀 TOP 3 FUND RECOMMENDATIONS FOR '{risk_appetite.upper()}' RISK GRADE:")
            print("========================================================================")
            print(recommendations[['amfi_code', 'scheme_name', 'Sharpe_Ratio', 'return_3yr_pct']].to_string(index=False))
            print("========================================================================\n")

    except Exception as e:
        print(f"❌ Error during computational routine compilation: {str(e)}")

if __name__ == "__main__":
    run_recommender()