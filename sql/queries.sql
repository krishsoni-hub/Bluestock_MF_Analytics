-- 1. Top 5 funds by AUM
SELECT fund_house, SUM(aum_crore) as total_aum 
FROM fact_aum 
GROUP BY fund_house 
ORDER BY total_aum DESC 
LIMIT 5;

-- 2. Average NAV per month for a fund
SELECT amfi_code, strftime('%Y-%m', date) as month, AVG(nav) as avg_nav 
FROM fact_nav 
GROUP BY amfi_code, month;

-- 3. Transactions by State
SELECT state, COUNT(*) as tx_count, SUM(amount_inr) as total_amount 
FROM fact_transactions 
GROUP BY state 
ORDER BY tx_count DESC;

-- 4. Funds with expense_ratio < 1%
SELECT scheme_name, expense_ratio_pct 
FROM fact_performance 
WHERE expense_ratio_pct < 1.0;