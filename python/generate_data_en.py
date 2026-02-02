import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# 1. Informal Market Data (10,000 traders)
informal_data = pd.DataFrame({
    'Trader_ID': [f'SD_T_{i:05d}' for i in range(1, 10001)],
    'Location': np.random.choice(['Bahri', 'Omdurman', 'Khartoum', 'North', 'South'], 10000),
    'Sector': np.random.choice(['Agriculture', 'Trade', 'Services', 'Handicrafts', 'Transportation'], 10000, p=[0.3, 0.4, 0.15, 0.1, 0.05]),
    'Daily_Volume': np.round(np.random.lognormal(mean=6.2, sigma=0.8, size=10000), 2),
    'Risk_Index': np.random.randint(3, 10, 10000),
    'Currency_Type': np.random.choice(['USD', 'SDG', 'Mixed'], 10000, p=[0.6, 0.3, 0.1]),
    'Is_Registered': np.random.choice(['Yes', 'No'], 10000, p=[0.12, 0.88])
})

# 2. Women's Microfinance Data (600 loans)
microfinance_data = pd.DataFrame({
    'Loan_ID': [f'WF_L_{i:03d}' for i in range(1, 601)],
    'Borrower_ID': [f'WomanAgri_{i:03d}' for i in range(1, 601)],
    'Project_Type': np.random.choice(['Agriculture', 'Trade', 'Services', 'Handicrafts'], 600, p=[0.5, 0.3, 0.15, 0.05]),
    'Loan_Amount': np.round(np.random.uniform(500, 5000, 600), 2),
    'Repayment_Rate': np.round(np.random.uniform(85, 99, 600), 2),
    'Job_Created': np.random.randint(1, 5, 600),
    'Impact_Score': np.random.randint(60, 98, 600)
})

# 3. Liquidity Risk Data (5 years daily)
dates = [datetime(2020,1,1) + timedelta(days=i) for i in range(1825)]
liquidity_data = pd.DataFrame({
    'Date': dates,
    'Parallel_Rate': np.round(np.random.normal(loc=550, scale=120, size=1825).clip(300, 850), 2),
    'Official_Rate': np.round(np.random.normal(loc=400, scale=50, size=1825).clip(350, 450), 2),
    'Inflation': np.round(np.random.uniform(25, 65, 1825), 1),
    'USD_Liquidity': np.round(np.abs(np.random.normal(loc=20, scale=8, size=1825)), 1),
    'CBOS_Intervention': np.random.choice(['Yes', 'No'], 1825, p=[0.15, 0.85])
})
liquidity_data['Spread'] = np.round(
    ((liquidity_data['Parallel_Rate'] - liquidity_data['Official_Rate']) / liquidity_data['Official_Rate']) * 100, 1
)

# Export to Excel file
with pd.ExcelWriter('Sudan_Finance_Portfolio_EN.xlsx') as writer:
    informal_data.to_excel(writer, sheet_name='Informal_Market', index=False)
    microfinance_data.to_excel(writer, sheet_name='Womens_Microfinance', index=False)
    liquidity_data.to_excel(writer, sheet_name='Liquidity_Risk', index=False)

print("Excel file successfully created!")
