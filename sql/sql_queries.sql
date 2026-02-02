-- Sudan Finance Portfolio - SQL Query Examples
-- Database: sudan_finance_portfolio.db

-- ========================================
-- 1. INFORMAL MARKET ANALYSIS
-- ========================================

-- 1.1 Top 10 traders by daily trading volume
SELECT Trader_ID, Location, Sector, Daily_Volume, Risk_Index
FROM informal_market
ORDER BY Daily_Volume DESC
LIMIT 10;

-- 1.2 Average trading volume by sector
SELECT Sector, 
       COUNT(*) as Trader_Count,
       ROUND(AVG(Daily_Volume), 2) as Avg_Volume,
       ROUND(MIN(Daily_Volume), 2) as Min_Volume,
       ROUND(MAX(Daily_Volume), 2) as Max_Volume
FROM informal_market
GROUP BY Sector
ORDER BY Avg_Volume DESC;

-- 1.3 Distribution of traders by location and registration status
SELECT Location, Is_Registered,
       COUNT(*) as Trader_Count,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) as Percentage
FROM informal_market
GROUP BY Location, Is_Registered
ORDER BY Location, Is_Registered;

-- 1.4 High-risk traders (Risk Index >= 7) by sector
SELECT Sector,
       COUNT(*) as High_Risk_Traders,
       ROUND(AVG(Daily_Volume), 2) as Avg_Volume
FROM informal_market
WHERE Risk_Index >= 7
GROUP BY Sector
ORDER BY High_Risk_Traders DESC;

-- 1.5 Currency preference by sector
SELECT Sector, Currency_Type,
       COUNT(*) as Trader_Count,
       ROUND(AVG(Daily_Volume), 2) as Avg_Volume
FROM informal_market
GROUP BY Sector, Currency_Type
ORDER BY Sector, Trader_Count DESC;

-- ========================================
-- 2. WOMEN'S MICROFINANCE ANALYSIS
-- ========================================

-- 2.1 Average loan amount and repayment rate by project type
SELECT Project_Type,
       COUNT(*) as Loan_Count,
       ROUND(AVG(Loan_Amount), 2) as Avg_Loan_Amount,
       ROUND(AVG(Repayment_Rate), 2) as Avg_Repayment_Rate,
       SUM(Job_Created) as Total_Jobs_Created
FROM womens_microfinance
GROUP BY Project_Type
ORDER BY Avg_Repayment_Rate DESC;

-- 2.2 High-performing loans (Repayment Rate >= 95%)
SELECT Loan_ID, Borrower_ID, Project_Type, 
       Loan_Amount, Repayment_Rate, Job_Created, Impact_Score
FROM womens_microfinance
WHERE Repayment_Rate >= 95
ORDER BY Impact_Score DESC;

-- 2.3 Loans at risk (Repayment Rate < 90%)
SELECT Project_Type,
       COUNT(*) as At_Risk_Loans,
       ROUND(AVG(Loan_Amount), 2) as Avg_Loan_Amount,
       ROUND(AVG(Repayment_Rate), 2) as Avg_Repayment_Rate
FROM womens_microfinance
WHERE Repayment_Rate < 90
GROUP BY Project_Type;

-- 2.4 Job creation efficiency (Jobs per USD)
SELECT Project_Type,
       SUM(Job_Created) as Total_Jobs,
       ROUND(SUM(Loan_Amount), 2) as Total_Loan_Amount,
       ROUND(SUM(Job_Created) * 1.0 / SUM(Loan_Amount), 4) as Jobs_Per_USD
FROM womens_microfinance
GROUP BY Project_Type
ORDER BY Jobs_Per_USD DESC;

-- 2.5 Top 10 highest impact loans
SELECT Loan_ID, Borrower_ID, Project_Type,
       Loan_Amount, Repayment_Rate, Job_Created, Impact_Score
FROM womens_microfinance
ORDER BY Impact_Score DESC
LIMIT 10;

-- ========================================
-- 3. LIQUIDITY RISK ANALYSIS
-- ========================================

-- 3.1 Average exchange rates and spread by year
SELECT strftime('%Y', Date) as Year,
       ROUND(AVG(Parallel_Rate), 2) as Avg_Parallel_Rate,
       ROUND(AVG(Official_Rate), 2) as Avg_Official_Rate,
       ROUND(AVG(Spread), 2) as Avg_Spread,
       ROUND(AVG(Inflation), 2) as Avg_Inflation
FROM liquidity_risk
GROUP BY Year
ORDER BY Year;

-- 3.2 Days with highest exchange rate volatility
SELECT Date, Parallel_Rate, Official_Rate, Spread, Inflation
FROM liquidity_risk
ORDER BY Spread DESC
LIMIT 20;

-- 3.3 Effect of central bank intervention on exchange rate spread
SELECT CBOS_Intervention,
       COUNT(*) as Days_Count,
       ROUND(AVG(Spread), 2) as Avg_Spread,
       ROUND(AVG(USD_Liquidity), 2) as Avg_USD_Liquidity,
       ROUND(AVG(Parallel_Rate), 2) as Avg_Parallel_Rate
FROM liquidity_risk
GROUP BY CBOS_Intervention;

-- 3.4 Monthly average inflation and exchange rate trends
SELECT strftime('%Y-%m', Date) as Month,
       ROUND(AVG(Parallel_Rate), 2) as Avg_Parallel_Rate,
       ROUND(AVG(Inflation), 2) as Avg_Inflation,
       ROUND(AVG(Spread), 2) as Avg_Spread
FROM liquidity_risk
GROUP BY Month
ORDER BY Month;

-- 3.5 Correlation between USD liquidity and exchange rate spread
SELECT 
       CASE 
           WHEN USD_Liquidity < 15 THEN 'Low (< 15M)'
           WHEN USD_Liquidity < 25 THEN 'Medium (15-25M)'
           ELSE 'High (> 25M)'
       END as Liquidity_Level,
       COUNT(*) as Days_Count,
       ROUND(AVG(Spread), 2) as Avg_Spread,
       ROUND(AVG(Parallel_Rate), 2) as Avg_Parallel_Rate
FROM liquidity_risk
GROUP BY Liquidity_Level
ORDER BY Liquidity_Level;

-- ========================================
-- 4. CROSS-TABLE ANALYSIS
-- ========================================

-- 4.1 Summary statistics for all datasets
SELECT 'Informal Market' as Dataset,
       COUNT(*) as Record_Count,
       'Traders' as Unit
FROM informal_market
UNION ALL
SELECT 'Women''s Microfinance' as Dataset,
       COUNT(*) as Record_Count,
       'Loans' as Unit
FROM womens_microfinance
UNION ALL
SELECT 'Liquidity Risk' as Dataset,
       COUNT(*) as Record_Count,
       'Days' as Unit
FROM liquidity_risk;

