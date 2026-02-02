import pandas as pd
import sqlite3
from sqlalchemy import create_engine

# Read Excel file
excel_file = 'Sudan_Finance_Portfolio_EN.xlsx'
print(f"Reading Excel file: {excel_file}")

# Read the three worksheets
informal_market = pd.read_excel(excel_file, sheet_name='Informal_Market')
microfinance = pd.read_excel(excel_file, sheet_name='Womens_Microfinance')
liquidity_risk = pd.read_excel(excel_file, sheet_name='Liquidity_Risk')

print(f"Informal Market: {len(informal_market)} rows")
print(f"Women's Microfinance: {len(microfinance)} rows")
print(f"Liquidity Risk: {len(liquidity_risk)} rows")

# Create SQLite database
db_file = 'sudan_finance_portfolio.db'
engine = create_engine(f'sqlite:///{db_file}')

# Export data to SQL database
print(f"\nCreating SQL database: {db_file}")
informal_market.to_sql('informal_market', engine, if_exists='replace', index=False)
microfinance.to_sql('womens_microfinance', engine, if_exists='replace', index=False)
liquidity_risk.to_sql('liquidity_risk', engine, if_exists='replace', index=False)

print("Database created successfully!")

# Create SQL query examples file
with open('sql_queries.sql', 'w', encoding='utf-8') as f:
    f.write("-- Sudan Finance Portfolio - SQL Query Examples\n")
    f.write("-- Database: sudan_finance_portfolio.db\n\n")
    
    f.write("-- ========================================\n")
    f.write("-- 1. INFORMAL MARKET ANALYSIS\n")
    f.write("-- ========================================\n\n")
    
    f.write("-- 1.1 Top 10 traders by daily trading volume\n")
    f.write("SELECT Trader_ID, Location, Sector, Daily_Volume, Risk_Index\n")
    f.write("FROM informal_market\n")
    f.write("ORDER BY Daily_Volume DESC\n")
    f.write("LIMIT 10;\n\n")
    
    f.write("-- 1.2 Average trading volume by sector\n")
    f.write("SELECT Sector, \n")
    f.write("       COUNT(*) as Trader_Count,\n")
    f.write("       ROUND(AVG(Daily_Volume), 2) as Avg_Volume,\n")
    f.write("       ROUND(MIN(Daily_Volume), 2) as Min_Volume,\n")
    f.write("       ROUND(MAX(Daily_Volume), 2) as Max_Volume\n")
    f.write("FROM informal_market\n")
    f.write("GROUP BY Sector\n")
    f.write("ORDER BY Avg_Volume DESC;\n\n")
    
    f.write("-- 1.3 Distribution of traders by location and registration status\n")
    f.write("SELECT Location, Is_Registered,\n")
    f.write("       COUNT(*) as Trader_Count,\n")
    f.write("       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) as Percentage\n")
    f.write("FROM informal_market\n")
    f.write("GROUP BY Location, Is_Registered\n")
    f.write("ORDER BY Location, Is_Registered;\n\n")
    
    f.write("-- 1.4 High-risk traders (Risk Index >= 7) by sector\n")
    f.write("SELECT Sector,\n")
    f.write("       COUNT(*) as High_Risk_Traders,\n")
    f.write("       ROUND(AVG(Daily_Volume), 2) as Avg_Volume\n")
    f.write("FROM informal_market\n")
    f.write("WHERE Risk_Index >= 7\n")
    f.write("GROUP BY Sector\n")
    f.write("ORDER BY High_Risk_Traders DESC;\n\n")
    
    f.write("-- 1.5 Currency preference by sector\n")
    f.write("SELECT Sector, Currency_Type,\n")
    f.write("       COUNT(*) as Trader_Count,\n")
    f.write("       ROUND(AVG(Daily_Volume), 2) as Avg_Volume\n")
    f.write("FROM informal_market\n")
    f.write("GROUP BY Sector, Currency_Type\n")
    f.write("ORDER BY Sector, Trader_Count DESC;\n\n")
    
    f.write("-- ========================================\n")
    f.write("-- 2. WOMEN'S MICROFINANCE ANALYSIS\n")
    f.write("-- ========================================\n\n")
    
    f.write("-- 2.1 Average loan amount and repayment rate by project type\n")
    f.write("SELECT Project_Type,\n")
    f.write("       COUNT(*) as Loan_Count,\n")
    f.write("       ROUND(AVG(Loan_Amount), 2) as Avg_Loan_Amount,\n")
    f.write("       ROUND(AVG(Repayment_Rate), 2) as Avg_Repayment_Rate,\n")
    f.write("       SUM(Job_Created) as Total_Jobs_Created\n")
    f.write("FROM womens_microfinance\n")
    f.write("GROUP BY Project_Type\n")
    f.write("ORDER BY Avg_Repayment_Rate DESC;\n\n")
    
    f.write("-- 2.2 High-performing loans (Repayment Rate >= 95%)\n")
    f.write("SELECT Loan_ID, Borrower_ID, Project_Type, \n")
    f.write("       Loan_Amount, Repayment_Rate, Job_Created, Impact_Score\n")
    f.write("FROM womens_microfinance\n")
    f.write("WHERE Repayment_Rate >= 95\n")
    f.write("ORDER BY Impact_Score DESC;\n\n")
    
    f.write("-- 2.3 Loans at risk (Repayment Rate < 90%)\n")
    f.write("SELECT Project_Type,\n")
    f.write("       COUNT(*) as At_Risk_Loans,\n")
    f.write("       ROUND(AVG(Loan_Amount), 2) as Avg_Loan_Amount,\n")
    f.write("       ROUND(AVG(Repayment_Rate), 2) as Avg_Repayment_Rate\n")
    f.write("FROM womens_microfinance\n")
    f.write("WHERE Repayment_Rate < 90\n")
    f.write("GROUP BY Project_Type;\n\n")
    
    f.write("-- 2.4 Job creation efficiency (Jobs per USD)\n")
    f.write("SELECT Project_Type,\n")
    f.write("       SUM(Job_Created) as Total_Jobs,\n")
    f.write("       ROUND(SUM(Loan_Amount), 2) as Total_Loan_Amount,\n")
    f.write("       ROUND(SUM(Job_Created) * 1.0 / SUM(Loan_Amount), 4) as Jobs_Per_USD\n")
    f.write("FROM womens_microfinance\n")
    f.write("GROUP BY Project_Type\n")
    f.write("ORDER BY Jobs_Per_USD DESC;\n\n")
    
    f.write("-- 2.5 Top 10 highest impact loans\n")
    f.write("SELECT Loan_ID, Borrower_ID, Project_Type,\n")
    f.write("       Loan_Amount, Repayment_Rate, Job_Created, Impact_Score\n")
    f.write("FROM womens_microfinance\n")
    f.write("ORDER BY Impact_Score DESC\n")
    f.write("LIMIT 10;\n\n")
    
    f.write("-- ========================================\n")
    f.write("-- 3. LIQUIDITY RISK ANALYSIS\n")
    f.write("-- ========================================\n\n")
    
    f.write("-- 3.1 Average exchange rates and spread by year\n")
    f.write("SELECT strftime('%Y', Date) as Year,\n")
    f.write("       ROUND(AVG(Parallel_Rate), 2) as Avg_Parallel_Rate,\n")
    f.write("       ROUND(AVG(Official_Rate), 2) as Avg_Official_Rate,\n")
    f.write("       ROUND(AVG(Spread), 2) as Avg_Spread,\n")
    f.write("       ROUND(AVG(Inflation), 2) as Avg_Inflation\n")
    f.write("FROM liquidity_risk\n")
    f.write("GROUP BY Year\n")
    f.write("ORDER BY Year;\n\n")
    
    f.write("-- 3.2 Days with highest exchange rate volatility\n")
    f.write("SELECT Date, Parallel_Rate, Official_Rate, Spread, Inflation\n")
    f.write("FROM liquidity_risk\n")
    f.write("ORDER BY Spread DESC\n")
    f.write("LIMIT 20;\n\n")
    
    f.write("-- 3.3 Effect of central bank intervention on exchange rate spread\n")
    f.write("SELECT CBOS_Intervention,\n")
    f.write("       COUNT(*) as Days_Count,\n")
    f.write("       ROUND(AVG(Spread), 2) as Avg_Spread,\n")
    f.write("       ROUND(AVG(USD_Liquidity), 2) as Avg_USD_Liquidity,\n")
    f.write("       ROUND(AVG(Parallel_Rate), 2) as Avg_Parallel_Rate\n")
    f.write("FROM liquidity_risk\n")
    f.write("GROUP BY CBOS_Intervention;\n\n")
    
    f.write("-- 3.4 Monthly average inflation and exchange rate trends\n")
    f.write("SELECT strftime('%Y-%m', Date) as Month,\n")
    f.write("       ROUND(AVG(Parallel_Rate), 2) as Avg_Parallel_Rate,\n")
    f.write("       ROUND(AVG(Inflation), 2) as Avg_Inflation,\n")
    f.write("       ROUND(AVG(Spread), 2) as Avg_Spread\n")
    f.write("FROM liquidity_risk\n")
    f.write("GROUP BY Month\n")
    f.write("ORDER BY Month;\n\n")
    
    f.write("-- 3.5 Correlation between USD liquidity and exchange rate spread\n")
    f.write("SELECT \n")
    f.write("       CASE \n")
    f.write("           WHEN USD_Liquidity < 15 THEN 'Low (< 15M)'\n")
    f.write("           WHEN USD_Liquidity < 25 THEN 'Medium (15-25M)'\n")
    f.write("           ELSE 'High (> 25M)'\n")
    f.write("       END as Liquidity_Level,\n")
    f.write("       COUNT(*) as Days_Count,\n")
    f.write("       ROUND(AVG(Spread), 2) as Avg_Spread,\n")
    f.write("       ROUND(AVG(Parallel_Rate), 2) as Avg_Parallel_Rate\n")
    f.write("FROM liquidity_risk\n")
    f.write("GROUP BY Liquidity_Level\n")
    f.write("ORDER BY Liquidity_Level;\n\n")
    
    f.write("-- ========================================\n")
    f.write("-- 4. CROSS-TABLE ANALYSIS\n")
    f.write("-- ========================================\n\n")
    
    f.write("-- 4.1 Summary statistics for all datasets\n")
    f.write("SELECT 'Informal Market' as Dataset,\n")
    f.write("       COUNT(*) as Record_Count,\n")
    f.write("       'Traders' as Unit\n")
    f.write("FROM informal_market\n")
    f.write("UNION ALL\n")
    f.write("SELECT 'Women''s Microfinance' as Dataset,\n")
    f.write("       COUNT(*) as Record_Count,\n")
    f.write("       'Loans' as Unit\n")
    f.write("FROM womens_microfinance\n")
    f.write("UNION ALL\n")
    f.write("SELECT 'Liquidity Risk' as Dataset,\n")
    f.write("       COUNT(*) as Record_Count,\n")
    f.write("       'Days' as Unit\n")
    f.write("FROM liquidity_risk;\n\n")

print("SQL query examples file created: sql_queries.sql")

# Test some queries
print("\n=== Testing SQL Queries ===")
conn = sqlite3.connect(db_file)

print("\n1. Top 5 traders by daily volume:")
query1 = "SELECT Trader_ID, Sector, Daily_Volume FROM informal_market ORDER BY Daily_Volume DESC LIMIT 5"
result1 = pd.read_sql_query(query1, conn)
print(result1)

print("\n2. Average loan amount by project type:")
query2 = "SELECT Project_Type, ROUND(AVG(Loan_Amount), 2) as Avg_Loan FROM womens_microfinance GROUP BY Project_Type"
result2 = pd.read_sql_query(query2, conn)
print(result2)

print("\n3. Average spread by central bank intervention:")
query3 = "SELECT CBOS_Intervention, ROUND(AVG(Spread), 2) as Avg_Spread FROM liquidity_risk GROUP BY CBOS_Intervention"
result3 = pd.read_sql_query(query3, conn)
print(result3)

conn.close()
print("\nSQL database creation completed successfully!")
