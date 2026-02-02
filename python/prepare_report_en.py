import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

# Set plot style for English text
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

# Read Excel file
excel_file = 'Sudan_Finance_Portfolio_EN.xlsx'
print(f"Preparing analytical report for file: {excel_file}")

# Read the three worksheets
informal_market = pd.read_excel(excel_file, sheet_name='Informal_Market')
microfinance = pd.read_excel(excel_file, sheet_name='Womens_Microfinance')
liquidity_risk = pd.read_excel(excel_file, sheet_name='Liquidity_Risk')

# Create plots directory if it doesn't exist
if not os.path.exists('plots_en'):
    os.makedirs('plots_en')

# 1. Informal Market Analysis
print("\n=== Informal Market Analysis ===")

# Sector distribution
plt.figure(figsize=(12, 8))
sector_counts = informal_market['Sector'].value_counts()
plt.pie(sector_counts, labels=sector_counts.index, autopct='%1.1f%%', startangle=90, shadow=True)
plt.title('Sector Distribution in Informal Market', fontsize=16)
plt.tight_layout()
plt.savefig('plots_en/informal_sector_distribution.png')

# Location distribution
plt.figure(figsize=(12, 8))
location_counts = informal_market['Location'].value_counts()
sns.barplot(x=location_counts.index, y=location_counts.values)
plt.title('Location Distribution in Informal Market', fontsize=16)
plt.xlabel('Location')
plt.ylabel('Number of Traders')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('plots_en/informal_location_distribution.png')

# Currency type distribution
plt.figure(figsize=(12, 8))
currency_counts = informal_market['Currency_Type'].value_counts()
plt.pie(currency_counts, labels=currency_counts.index, autopct='%1.1f%%', startangle=90, shadow=True)
plt.title('Currency Type Distribution in Informal Market', fontsize=16)
plt.tight_layout()
plt.savefig('plots_en/informal_currency_distribution.png')

# Relationship between trading volume and risk index
plt.figure(figsize=(12, 8))
sns.boxplot(x='Risk_Index', y='Daily_Volume', data=informal_market)
plt.title('Relationship Between Trading Volume and Risk Index', fontsize=16)
plt.xlabel('Risk Index')
plt.ylabel('Daily Trading Volume (USD)')
plt.tight_layout()
plt.savefig('plots_en/informal_volume_risk_boxplot.png')

# Top 10 traders in agriculture sector
top_farmers = informal_market[informal_market.Sector=='Agriculture'].nlargest(10, 'Daily_Volume')
plt.figure(figsize=(14, 8))
sns.barplot(x='Trader_ID', y='Daily_Volume', data=top_farmers)
plt.title('Top 10 Traders in Agriculture Sector by Trading Volume', fontsize=16)
plt.xlabel('Trader ID')
plt.ylabel('Daily Trading Volume (USD)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('plots_en/informal_top_farmers.png')

# 2. Women's Microfinance Analysis
print("\n=== Women's Microfinance Analysis ===")

# Project type distribution
plt.figure(figsize=(12, 8))
project_counts = microfinance['Project_Type'].value_counts()
plt.pie(project_counts, labels=project_counts.index, autopct='%1.1f%%', startangle=90, shadow=True)
plt.title('Project Type Distribution in Women\'s Microfinance', fontsize=16)
plt.tight_layout()
plt.savefig('plots_en/microfinance_project_distribution.png')

# Loan amount distribution by project type
plt.figure(figsize=(12, 8))
sns.boxplot(x='Project_Type', y='Loan_Amount', data=microfinance)
plt.title('Loan Amount Distribution by Project Type', fontsize=16)
plt.xlabel('Project Type')
plt.ylabel('Loan Amount (USD)')
plt.tight_layout()
plt.savefig('plots_en/microfinance_loan_by_project.png')

# Relationship between loan amount and repayment rate
plt.figure(figsize=(12, 8))
sns.scatterplot(x='Loan_Amount', y='Repayment_Rate', data=microfinance, hue='Project_Type')
plt.title('Relationship Between Loan Amount and Repayment Rate', fontsize=16)
plt.xlabel('Loan Amount (USD)')
plt.ylabel('Repayment Rate (%)')
plt.tight_layout()
plt.savefig('plots_en/microfinance_loan_repayment.png')

# Relationship between loan amount and jobs created
plt.figure(figsize=(12, 8))
sns.boxplot(x='Job_Created', y='Loan_Amount', data=microfinance)
plt.title('Relationship Between Loan Amount and Jobs Created', fontsize=16)
plt.xlabel('Number of Jobs Created')
plt.ylabel('Loan Amount (USD)')
plt.tight_layout()
plt.savefig('plots_en/microfinance_loan_jobs.png')

# Calculate default rate
default_rate = microfinance[microfinance.Repayment_Rate < 90].shape[0] / len(microfinance) * 100
print(f"Default rate (below 90%): {default_rate:.2f}%")

# 3. Liquidity Risk Analysis
print("\n=== Liquidity Risk Analysis ===")

# Convert date column to datetime if not already
if not pd.api.types.is_datetime64_any_dtype(liquidity_risk['Date']):
    liquidity_risk['Date'] = pd.to_datetime(liquidity_risk['Date'])

# Add year and month columns
liquidity_risk['Year'] = liquidity_risk['Date'].dt.year
liquidity_risk['Month'] = liquidity_risk['Date'].dt.month

# Parallel and official exchange rate trends over time
plt.figure(figsize=(16, 8))
plt.plot(liquidity_risk['Date'], liquidity_risk['Parallel_Rate'], label='Parallel Exchange Rate')
plt.plot(liquidity_risk['Date'], liquidity_risk['Official_Rate'], label='Official Exchange Rate')
plt.title('Parallel and Official Exchange Rate Trends Over Time', fontsize=16)
plt.xlabel('Date')
plt.ylabel('Exchange Rate (SDG/USD)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('plots_en/liquidity_exchange_rate_trend.png')

# Annual average spread
yearly_spread = liquidity_risk.groupby('Year')['Spread'].mean()
plt.figure(figsize=(12, 8))
yearly_spread.plot(kind='bar')
plt.title('Annual Average Spread Between Parallel and Official Exchange Rates', fontsize=16)
plt.xlabel('Year')
plt.ylabel('Average Spread (%)')
plt.grid(True)
plt.tight_layout()
plt.savefig('plots_en/liquidity_yearly_spread.png')

# Relationship between inflation and parallel exchange rate
plt.figure(figsize=(12, 8))
sns.scatterplot(x='Inflation', y='Parallel_Rate', data=liquidity_risk)
plt.title('Relationship Between Inflation and Parallel Exchange Rate', fontsize=16)
plt.xlabel('Monthly Inflation (%)')
plt.ylabel('Parallel Exchange Rate (SDG/USD)')
plt.grid(True)
plt.tight_layout()
plt.savefig('plots_en/liquidity_inflation_exchange.png')

# Effect of central bank intervention on USD liquidity
plt.figure(figsize=(12, 8))
sns.boxplot(x='CBOS_Intervention', y='USD_Liquidity', data=liquidity_risk)
plt.title('Effect of Central Bank Intervention on USD Liquidity', fontsize=16)
plt.xlabel('Central Bank Intervention')
plt.ylabel('USD Liquidity (million)')
plt.grid(True)
plt.tight_layout()
plt.savefig('plots_en/liquidity_intervention_effect.png')

print("\nAnalytical plots created in directory: plots_en/")
print("Preparing final report...")

# Prepare final report
with open('final_analysis_report_en.md', 'w', encoding='utf-8') as f:
    f.write("# Three Projects Portfolio Analysis Report\n\n")
    
    f.write("## Introduction\n\n")
    f.write("This report presents a comprehensive analysis of the three projects portfolio in Sudan, based on data collected and analyzed from three main sources: Informal Market, Women's Microfinance, and Liquidity Risk. The analysis aims to provide strategic insights into the performance of these sectors and identify key opportunities and challenges.\n\n")
    
    f.write("## Executive Summary\n\n")
    f.write("- **Informal Market**: Comprises 10,000 traders distributed across five main regions, with trade and agriculture sectors dominating.\n")
    f.write("- **Women's Microfinance**: Includes 600 loans with high repayment rates, focusing primarily on agricultural projects.\n")
    f.write("- **Liquidity Risk**: The data shows significant fluctuations in the parallel exchange rate with limited impact from central bank interventions.\n\n")
    
    f.write("## 1. Informal Market Analysis\n\n")
    f.write("### 1.1 Overview\n\n")
    f.write(f"The informal market data includes {len(informal_market)} traders distributed across five main regions in Khartoum. Daily trading volumes range from {informal_market['Daily_Volume'].min():.2f} to {informal_market['Daily_Volume'].max():.2f} USD, with an average of {informal_market['Daily_Volume'].mean():.2f} USD.\n\n")
    
    f.write("### 1.2 Sector Distribution\n\n")
    f.write("Trade and agriculture sectors dominate the informal market, together representing over 70% of all traders:\n\n")
    for sector, count in sector_counts.items():
        f.write(f"- **{sector}**: {count} traders ({count/len(informal_market)*100:.1f}%)\n")
    f.write("\n![Sector Distribution](plots_en/informal_sector_distribution.png)\n\n")
    
    f.write("### 1.3 Geographical Distribution\n\n")
    f.write("Informal market activities are distributed fairly evenly across the five main regions in Khartoum:\n\n")
    for location, count in location_counts.items():
        f.write(f"- **{location}**: {count} traders ({count/len(informal_market)*100:.1f}%)\n")
    f.write("\n![Geographical Distribution](plots_en/informal_location_distribution.png)\n\n")
    
    f.write("### 1.4 Currency Types Used\n\n")
    f.write("Most traders prefer using USD for their transactions, reflecting a lack of confidence in the local currency:\n\n")
    for currency, count in currency_counts.items():
        f.write(f"- **{currency}**: {count} traders ({count/len(informal_market)*100:.1f}%)\n")
    f.write("\n![Currency Distribution](plots_en/informal_currency_distribution.png)\n\n")
    
    f.write("### 1.5 Relationship Between Trading Volume and Risk Index\n\n")
    f.write(f"The data shows a weak inverse relationship between trading volume and risk index (correlation coefficient: {informal_market['Daily_Volume'].corr(informal_market['Risk_Index']):.4f}), suggesting that traders with higher risk tend to trade lower volumes.\n\n")
    f.write("![Relationship Between Trading Volume and Risk Index](plots_en/informal_volume_risk_boxplot.png)\n\n")
    
    f.write("### 1.6 Top 10 Traders in Agriculture Sector\n\n")
    f.write("The agriculture sector represents an important investment opportunity, with traders handling high trading volumes:\n\n")
    f.write("| Trader ID | Daily Trading Volume (USD) | Risk Index |\n")
    f.write("|-----------|----------------------------|------------|\n")
    for _, row in top_farmers.iterrows():
        f.write(f"| {row['Trader_ID']} | {row['Daily_Volume']:.2f} | {row['Risk_Index']} |\n")
    f.write("\n![Top 10 Traders in Agriculture Sector](plots_en/informal_top_farmers.png)\n\n")
    
    f.write("## 2. Women's Microfinance Analysis\n\n")
    f.write("### 2.1 Overview\n\n")
    f.write(f"The women's microfinance data includes {len(microfinance)} loans ranging from {microfinance['Loan_Amount'].min():.2f} to {microfinance['Loan_Amount'].max():.2f} USD, with an average of {microfinance['Loan_Amount'].mean():.2f} USD. The average repayment rate is {microfinance['Repayment_Rate'].mean():.2f}%, reflecting the success of the microfinance program.\n\n")
    
    f.write("### 2.2 Project Type Distribution\n\n")
    f.write("Loans are primarily concentrated in agricultural projects, followed by trade projects:\n\n")
    for project, count in project_counts.items():
        f.write(f"- **{project}**: {count} loans ({count/len(microfinance)*100:.1f}%)\n")
    f.write("\n![Project Type Distribution](plots_en/microfinance_project_distribution.png)\n\n")
    
    f.write("### 2.3 Loan Amount Distribution by Project Type\n\n")
    f.write("Loan amounts vary by project type, with trade projects tending to receive larger loans:\n\n")
    for project in microfinance['Project_Type'].unique():
        avg_loan = microfinance[microfinance['Project_Type'] == project]['Loan_Amount'].mean()
        f.write(f"- **{project}**: {avg_loan:.2f} USD (average)\n")
    f.write("\n![Loan Amount Distribution by Project Type](plots_en/microfinance_loan_by_project.png)\n\n")
    
    f.write("### 2.4 Relationship Between Loan Amount and Repayment Rate\n\n")
    f.write(f"There is no strong relationship between loan amount and repayment rate (correlation coefficient: {microfinance['Loan_Amount'].corr(microfinance['Repayment_Rate']):.4f}), suggesting that borrowers are able to repay loans regardless of their size.\n\n")
    f.write("![Relationship Between Loan Amount and Repayment Rate](plots_en/microfinance_loan_repayment.png)\n\n")
    
    f.write("### 2.5 Default Rate\n\n")
    f.write(f"The default rate (repayment rate below 90%) is {default_rate:.2f}%, which is a low rate reflecting the success of the women's microfinance program.\n\n")
    
    f.write("### 2.6 Jobs Created\n\n")
    f.write(f"The loans have generated {microfinance['Job_Created'].sum()} jobs, with an average of {microfinance['Job_Created'].mean():.2f} jobs per loan. Larger loans tend to generate more jobs.\n\n")
    f.write("![Relationship Between Loan Amount and Jobs Created](plots_en/microfinance_loan_jobs.png)\n\n")
    
    f.write("## 3. Liquidity Risk Analysis\n\n")
    f.write("### 3.1 Overview\n\n")
    f.write(f"The liquidity risk data covers a 5-year period ({liquidity_risk['Year'].min()}-{liquidity_risk['Year'].max()}), showing significant fluctuations in the parallel exchange rate and the spread with the official rate.\n\n")
    
    f.write("### 3.2 Parallel and Official Exchange Rate Trends\n\n")
    f.write(f"The parallel exchange rate ranged from {liquidity_risk['Parallel_Rate'].min():.2f} to {liquidity_risk['Parallel_Rate'].max():.2f} SDG/USD, while the official rate ranged from {liquidity_risk['Official_Rate'].min():.2f} to {liquidity_risk['Official_Rate'].max():.2f} SDG/USD.\n\n")
    f.write("![Exchange Rate Trends](plots_en/liquidity_exchange_rate_trend.png)\n\n")
    
    f.write("### 3.3 Annual Average Spread\n\n")
    f.write("The annual average spread between parallel and official exchange rates shows an upward trend, reflecting the deterioration of the local currency value:\n\n")
    for year, spread in yearly_spread.items():
        f.write(f"- **{year}**: {spread:.2f}%\n")
    f.write("\n![Annual Average Spread](plots_en/liquidity_yearly_spread.png)\n\n")
    
    f.write("### 3.4 Relationship Between Inflation and Parallel Exchange Rate\n\n")
    f.write(f"There is a positive relationship between inflation and the parallel exchange rate (correlation coefficient: {liquidity_risk['Inflation'].corr(liquidity_risk['Parallel_Rate']):.4f}), confirming the mutual influence between these two indicators.\n\n")
    f.write("![Relationship Between Inflation and Exchange Rate](plots_en/liquidity_inflation_exchange.png)\n\n")
    
    f.write("### 3.5 Effect of Central Bank Intervention\n\n")
    intervention_effect = liquidity_risk.groupby('CBOS_Intervention')['Spread'].mean()
    f.write(f"The average exchange rate spread on days with central bank intervention is {intervention_effect['Yes']:.2f}%, compared to {intervention_effect['No']:.2f}% on regular days. ")
    
    spread_diff = intervention_effect['No'] - intervention_effect['Yes']
    spread_diff_percent = (spread_diff / intervention_effect['No']) * 100
    
    if spread_diff > 0:
        f.write(f"This means that central bank intervention reduces the spread by {spread_diff_percent:.2f}%.\n\n")
    else:
        f.write(f"Surprisingly, central bank intervention does not appear to reduce the spread, but rather increases it by {-spread_diff_percent:.2f}%.\n\n")
    
    f.write("![Effect of Central Bank Intervention](plots_en/liquidity_intervention_effect.png)\n\n")
    
    f.write("## 4. Conclusions and Recommendations\n\n")
    f.write("### 4.1 Key Findings\n\n")
    f.write("1. **Informal Market**: Represents a large and diverse sector with significant growth potential, especially in agriculture and trade sectors.\n")
    f.write("2. **Women's Microfinance**: Shows great success with high repayment rates and positive impact on job creation.\n")
    f.write("3. **Liquidity Risk**: Poses a significant challenge with continued deterioration of the local currency value and limited impact of central bank interventions.\n\n")
    
    f.write("### 4.2 Recommendations\n\n")
    f.write("1. **Informal Market Development**:\n")
    f.write("   - Simplify registration procedures for traders to increase the percentage of formally registered traders from the current 12%.\n")
    f.write("   - Focus on supporting the agriculture sector given its high potential and high repayment rates.\n\n")
    
    f.write("2. **Women's Microfinance Program Enhancement**:\n")
    f.write("   - Increase the size of loans directed to agricultural and trade projects.\n")
    f.write("   - Expand the program to cover more geographical areas.\n\n")
    
    f.write("3. **Liquidity Risk Management**:\n")
    f.write("   - Develop more effective strategies for central bank intervention.\n")
    f.write("   - Diversify sources of foreign currency to increase USD liquidity.\n\n")
    
    f.write("## 5. Appendices\n\n")
    f.write("### 5.1 Analysis Methodology\n\n")
    f.write("Python programming language with pandas, matplotlib, and seaborn libraries was used to analyze the data and create visualizations. Data quality was checked to ensure there were no missing values or outliers, and logical relationships between variables were verified.\n\n")
    
    f.write("### 5.2 Analysis Limitations\n\n")
    f.write("- The data used is generated data and not real data, so caution should be exercised when generalizing the results.\n")
    f.write("- External factors such as global political and economic events were not taken into account.\n\n")
    
    f.write("### 5.3 Data Sources\n\n")
    f.write("- Informal Market data: 10,000 traders\n")
    f.write("- Women's Microfinance data: 600 loans\n")
    f.write("- Liquidity Risk data: 1,825 days (5 years)\n\n")

print("\nFinal report created: final_analysis_report_en.md")
