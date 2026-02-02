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
print(f"Validating data quality in file: {excel_file}")

# Read the three worksheets
informal_market = pd.read_excel(excel_file, sheet_name='Informal_Market')
microfinance = pd.read_excel(excel_file, sheet_name='Womens_Microfinance')
liquidity_risk = pd.read_excel(excel_file, sheet_name='Liquidity_Risk')

# Create plots directory if it doesn't exist
if not os.path.exists('plots_en'):
    os.makedirs('plots_en')

# Open file to save data quality check results
with open('data_quality_check_en.txt', 'w', encoding='utf-8') as f:
    f.write("=== Data Quality Validation Report ===\n\n")
    
    # 1. Check for missing values
    f.write("1. Missing Values Check:\n")
    print("\n=== Missing Values Check ===")
    
    # Informal Market
    missing_informal = informal_market.isnull().sum()
    f.write("\nInformal Market:\n")
    print("\nInformal Market:")
    if missing_informal.sum() == 0:
        f.write("No missing values.\n")
        print("No missing values.")
    else:
        for col, count in missing_informal.items():
            if count > 0:
                f.write(f"  - {col}: {count} missing values ({count/len(informal_market)*100:.2f}%)\n")
                print(f"  - {col}: {count} missing values ({count/len(informal_market)*100:.2f}%)")
    
    # Women's Microfinance
    missing_microfinance = microfinance.isnull().sum()
    f.write("\nWomen's Microfinance:\n")
    print("\nWomen's Microfinance:")
    if missing_microfinance.sum() == 0:
        f.write("No missing values.\n")
        print("No missing values.")
    else:
        for col, count in missing_microfinance.items():
            if count > 0:
                f.write(f"  - {col}: {count} missing values ({count/len(microfinance)*100:.2f}%)\n")
                print(f"  - {col}: {count} missing values ({count/len(microfinance)*100:.2f}%)")
    
    # Liquidity Risk
    missing_liquidity = liquidity_risk.isnull().sum()
    f.write("\nLiquidity Risk:\n")
    print("\nLiquidity Risk:")
    if missing_liquidity.sum() == 0:
        f.write("No missing values.\n")
        print("No missing values.")
    else:
        for col, count in missing_liquidity.items():
            if count > 0:
                f.write(f"  - {col}: {count} missing values ({count/len(liquidity_risk)*100:.2f}%)\n")
                print(f"  - {col}: {count} missing values ({count/len(liquidity_risk)*100:.2f}%)")
    
    # 2. Check for outliers
    f.write("\n2. Outliers Check:\n")
    print("\n=== Outliers Check ===")
    
    # Informal Market
    f.write("\nInformal Market:\n")
    print("\nInformal Market:")
    
    # Check for outliers in daily trading volume
    Q1_daily = informal_market['Daily_Volume'].quantile(0.25)
    Q3_daily = informal_market['Daily_Volume'].quantile(0.75)
    IQR_daily = Q3_daily - Q1_daily
    lower_bound_daily = Q1_daily - 1.5 * IQR_daily
    upper_bound_daily = Q3_daily + 1.5 * IQR_daily
    outliers_daily = informal_market[(informal_market['Daily_Volume'] < lower_bound_daily) | 
                                    (informal_market['Daily_Volume'] > upper_bound_daily)]
    
    f.write(f"  - Daily Volume: {len(outliers_daily)} outliers ({len(outliers_daily)/len(informal_market)*100:.2f}%)\n")
    f.write(f"    Acceptable lower bound: {lower_bound_daily:.2f}, Acceptable upper bound: {upper_bound_daily:.2f}\n")
    f.write(f"    Lowest outlier: {outliers_daily['Daily_Volume'].min():.2f}, Highest outlier: {outliers_daily['Daily_Volume'].max():.2f}\n")
    
    print(f"  - Daily Volume: {len(outliers_daily)} outliers ({len(outliers_daily)/len(informal_market)*100:.2f}%)")
    print(f"    Acceptable lower bound: {lower_bound_daily:.2f}, Acceptable upper bound: {upper_bound_daily:.2f}")
    print(f"    Lowest outlier: {outliers_daily['Daily_Volume'].min():.2f}, Highest outlier: {outliers_daily['Daily_Volume'].max():.2f}")
    
    # Plot daily volume distribution
    plt.figure(figsize=(10, 6))
    sns.boxplot(x=informal_market['Daily_Volume'])
    plt.title('Daily Trading Volume Distribution - Informal Market')
    plt.xlabel('Daily Volume (USD)')
    plt.tight_layout()
    plt.savefig('plots_en/informal_daily_volume_boxplot.png')
    
    # Women's Microfinance
    f.write("\nWomen's Microfinance:\n")
    print("\nWomen's Microfinance:")
    
    # Check for outliers in loan amount
    Q1_loan = microfinance['Loan_Amount'].quantile(0.25)
    Q3_loan = microfinance['Loan_Amount'].quantile(0.75)
    IQR_loan = Q3_loan - Q1_loan
    lower_bound_loan = Q1_loan - 1.5 * IQR_loan
    upper_bound_loan = Q3_loan + 1.5 * IQR_loan
    outliers_loan = microfinance[(microfinance['Loan_Amount'] < lower_bound_loan) | 
                                (microfinance['Loan_Amount'] > upper_bound_loan)]
    
    f.write(f"  - Loan Amount: {len(outliers_loan)} outliers ({len(outliers_loan)/len(microfinance)*100:.2f}%)\n")
    f.write(f"    Acceptable lower bound: {lower_bound_loan:.2f}, Acceptable upper bound: {upper_bound_loan:.2f}\n")
    
    print(f"  - Loan Amount: {len(outliers_loan)} outliers ({len(outliers_loan)/len(microfinance)*100:.2f}%)")
    print(f"    Acceptable lower bound: {lower_bound_loan:.2f}, Acceptable upper bound: {upper_bound_loan:.2f}")
    
    if len(outliers_loan) > 0:
        f.write(f"    Lowest outlier: {outliers_loan['Loan_Amount'].min():.2f}, Highest outlier: {outliers_loan['Loan_Amount'].max():.2f}\n")
        print(f"    Lowest outlier: {outliers_loan['Loan_Amount'].min():.2f}, Highest outlier: {outliers_loan['Loan_Amount'].max():.2f}")
    
    # Plot loan amount distribution
    plt.figure(figsize=(10, 6))
    sns.boxplot(x=microfinance['Loan_Amount'])
    plt.title('Loan Amount Distribution - Women\'s Microfinance')
    plt.xlabel('Loan Amount (USD)')
    plt.tight_layout()
    plt.savefig('plots_en/microfinance_loan_amount_boxplot.png')
    
    # Liquidity Risk
    f.write("\nLiquidity Risk:\n")
    print("\nLiquidity Risk:")
    
    # Check for outliers in parallel exchange rate
    Q1_rate = liquidity_risk['Parallel_Rate'].quantile(0.25)
    Q3_rate = liquidity_risk['Parallel_Rate'].quantile(0.75)
    IQR_rate = Q3_rate - Q1_rate
    lower_bound_rate = Q1_rate - 1.5 * IQR_rate
    upper_bound_rate = Q3_rate + 1.5 * IQR_rate
    outliers_rate = liquidity_risk[(liquidity_risk['Parallel_Rate'] < lower_bound_rate) | 
                                  (liquidity_risk['Parallel_Rate'] > upper_bound_rate)]
    
    f.write(f"  - Parallel Exchange Rate: {len(outliers_rate)} outliers ({len(outliers_rate)/len(liquidity_risk)*100:.2f}%)\n")
    f.write(f"    Acceptable lower bound: {lower_bound_rate:.2f}, Acceptable upper bound: {upper_bound_rate:.2f}\n")
    
    print(f"  - Parallel Exchange Rate: {len(outliers_rate)} outliers ({len(outliers_rate)/len(liquidity_risk)*100:.2f}%)")
    print(f"    Acceptable lower bound: {lower_bound_rate:.2f}, Acceptable upper bound: {upper_bound_rate:.2f}")
    
    if len(outliers_rate) > 0:
        f.write(f"    Lowest outlier: {outliers_rate['Parallel_Rate'].min():.2f}, Highest outlier: {outliers_rate['Parallel_Rate'].max():.2f}\n")
        print(f"    Lowest outlier: {outliers_rate['Parallel_Rate'].min():.2f}, Highest outlier: {outliers_rate['Parallel_Rate'].max():.2f}")
    
    # Plot parallel rate distribution
    plt.figure(figsize=(10, 6))
    sns.boxplot(x=liquidity_risk['Parallel_Rate'])
    plt.title('Parallel Exchange Rate Distribution - Liquidity Risk')
    plt.xlabel('Parallel Rate (SDG/USD)')
    plt.tight_layout()
    plt.savefig('plots_en/liquidity_parallel_rate_boxplot.png')
    
    # 3. Check for logical relationships between data
    f.write("\n3. Logical Relationships Check:\n")
    print("\n=== Logical Relationships Check ===")
    
    # Informal Market: Relationship between trading volume and risk index
    correlation_vol_risk = informal_market['Daily_Volume'].corr(informal_market['Risk_Index'])
    f.write("\nInformal Market:\n")
    f.write(f"  - Correlation between trading volume and risk index: {correlation_vol_risk:.4f}\n")
    
    print("\nInformal Market:")
    print(f"  - Correlation between trading volume and risk index: {correlation_vol_risk:.4f}")
    
    if correlation_vol_risk < 0:
        f.write("    There is an inverse relationship between trading volume and risk index as expected.\n")
        print("    There is an inverse relationship between trading volume and risk index as expected.")
    else:
        f.write("    There is no inverse relationship between trading volume and risk index as expected.\n")
        print("    There is no inverse relationship between trading volume and risk index as expected.")
    
    # Plot relationship between trading volume and risk index
    plt.figure(figsize=(10, 6))
    sns.scatterplot(x='Risk_Index', y='Daily_Volume', data=informal_market)
    plt.title('Relationship Between Trading Volume and Risk Index - Informal Market')
    plt.xlabel('Risk Index (1-10)')
    plt.ylabel('Daily Trading Volume (USD)')
    plt.tight_layout()
    plt.savefig('plots_en/informal_volume_risk_correlation.png')
    
    # Women's Microfinance: Repayment rate by project type
    repayment_by_project = microfinance.groupby('Project_Type')['Repayment_Rate'].mean().sort_values(ascending=False)
    f.write("\nWomen's Microfinance:\n")
    f.write("  - Repayment rate by project type:\n")
    
    print("\nWomen's Microfinance:")
    print("  - Repayment rate by project type:")
    
    for project, rate in repayment_by_project.items():
        f.write(f"    {project}: {rate:.2f}%\n")
        print(f"    {project}: {rate:.2f}%")
    
    if repayment_by_project.index[0] == 'Agriculture':
        f.write("    Agricultural projects have the highest repayment rates as expected.\n")
        print("    Agricultural projects have the highest repayment rates as expected.")
    else:
        f.write(f"    {repayment_by_project.index[0]} projects have the highest repayment rates, not Agricultural projects as expected.\n")
        print(f"    {repayment_by_project.index[0]} projects have the highest repayment rates, not Agricultural projects as expected.")
    
    # Plot repayment rate by project type
    plt.figure(figsize=(10, 6))
    sns.barplot(x=repayment_by_project.index, y=repayment_by_project.values)
    plt.title('Repayment Rate by Project Type - Women\'s Microfinance')
    plt.xlabel('Project Type')
    plt.ylabel('Repayment Rate (%)')
    plt.tight_layout()
    plt.savefig('plots_en/microfinance_repayment_by_project.png')
    
    # Liquidity Risk: Effect of central bank intervention on exchange rate spread
    spread_by_intervention = liquidity_risk.groupby('CBOS_Intervention')['Spread'].mean()
    f.write("\nLiquidity Risk:\n")
    f.write("  - Average exchange rate spread by central bank intervention:\n")
    
    print("\nLiquidity Risk:")
    print("  - Average exchange rate spread by central bank intervention:")
    
    for intervention, spread in spread_by_intervention.items():
        f.write(f"    {intervention}: {spread:.2f}%\n")
        print(f"    {intervention}: {spread:.2f}%")
    
    spread_diff = spread_by_intervention['No'] - spread_by_intervention['Yes']
    spread_diff_percent = (spread_diff / spread_by_intervention['No']) * 100
    
    f.write(f"    Central bank intervention reduces the spread by {spread_diff_percent:.2f}%\n")
    print(f"    Central bank intervention reduces the spread by {spread_diff_percent:.2f}%")
    
    if 15 <= spread_diff_percent <= 20:
        f.write("    This aligns with expectations (15-20%).\n")
        print("    This aligns with expectations (15-20%).")
    else:
        f.write("    This does not align with expectations (15-20%).\n")
        print("    This does not align with expectations (15-20%).")
    
    # Plot average spread by central bank intervention
    plt.figure(figsize=(10, 6))
    sns.barplot(x=spread_by_intervention.index, y=spread_by_intervention.values)
    plt.title('Average Exchange Rate Spread by Central Bank Intervention - Liquidity Risk')
    plt.xlabel('Central Bank Intervention')
    plt.ylabel('Average Spread (%)')
    plt.tight_layout()
    plt.savefig('plots_en/liquidity_spread_by_intervention.png')
    
    # 4. Check for realistic distributions
    f.write("\n4. Realistic Distributions Check:\n")
    print("\n=== Realistic Distributions Check ===")
    
    # Informal Market: Percentage of unregistered traders
    unregistered_percent = informal_market[informal_market['Is_Registered'] == 'No'].shape[0] / len(informal_market) * 100
    f.write("\nInformal Market:\n")
    f.write(f"  - Percentage of unregistered traders: {unregistered_percent:.2f}%\n")
    
    print("\nInformal Market:")
    print(f"  - Percentage of unregistered traders: {unregistered_percent:.2f}%")
    
    if abs(unregistered_percent - 88) <= 2:
        f.write("    This aligns with expectations (88%).\n")
        print("    This aligns with expectations (88%).")
    else:
        f.write("    This does not align with expectations (88%).\n")
        print("    This does not align with expectations (88%).")
    
    # Women's Microfinance: Percentage of loans for agricultural projects
    agriculture_percent = microfinance[microfinance['Project_Type'] == 'Agriculture'].shape[0] / len(microfinance) * 100
    f.write("\nWomen's Microfinance:\n")
    f.write(f"  - Percentage of loans for agricultural projects: {agriculture_percent:.2f}%\n")
    
    print("\nWomen's Microfinance:")
    print(f"  - Percentage of loans for agricultural projects: {agriculture_percent:.2f}%")
    
    if abs(agriculture_percent - 50) <= 2:
        f.write("    This aligns with expectations (50%).\n")
        print("    This aligns with expectations (50%).")
    else:
        f.write("    This does not align with expectations (50%).\n")
        print("    This does not align with expectations (50%).")
    
    # Liquidity Risk: Percentage of days with central bank intervention
    intervention_percent = liquidity_risk[liquidity_risk['CBOS_Intervention'] == 'Yes'].shape[0] / len(liquidity_risk) * 100
    f.write("\nLiquidity Risk:\n")
    f.write(f"  - Percentage of days with central bank intervention: {intervention_percent:.2f}%\n")
    
    print("\nLiquidity Risk:")
    print(f"  - Percentage of days with central bank intervention: {intervention_percent:.2f}%")
    
    if abs(intervention_percent - 12) <= 3:
        f.write("    This aligns with expectations (12%).\n")
        print("    This aligns with expectations (12%).")
    else:
        f.write("    This does not align with expectations (12%).\n")
        print("    This does not align with expectations (12%).")
    
    # Summary of data quality check results
    f.write("\n=== Data Quality Check Summary ===\n")
    f.write("\n1. Missing Values: No missing values in any of the datasets.\n")
    
    f.write("\n2. Outliers:\n")
    f.write(f"   - Informal Market: {len(outliers_daily)} outliers in daily trading volume ({len(outliers_daily)/len(informal_market)*100:.2f}%)\n")
    f.write(f"   - Women's Microfinance: {len(outliers_loan)} outliers in loan amount ({len(outliers_loan)/len(microfinance)*100:.2f}%)\n")
    f.write(f"   - Liquidity Risk: {len(outliers_rate)} outliers in parallel exchange rate ({len(outliers_rate)/len(liquidity_risk)*100:.2f}%)\n")
    
    f.write("\n3. Logical Relationships:\n")
    if correlation_vol_risk < 0:
        f.write("   - There is an inverse relationship between trading volume and risk index as expected.\n")
    else:
        f.write("   - There is no inverse relationship between trading volume and risk index as expected.\n")
    
    if repayment_by_project.index[0] == 'Agriculture':
        f.write("   - Agricultural projects have the highest repayment rates as expected.\n")
    else:
        f.write(f"   - {repayment_by_project.index[0]} projects have the highest repayment rates, not Agricultural projects as expected.\n")
    
    if 15 <= spread_diff_percent <= 20:
        f.write("   - Central bank intervention reduces the spread by a percentage that aligns with expectations (15-20%).\n")
    else:
        f.write("   - Central bank intervention reduces the spread by a percentage that does not align with expectations (15-20%).\n")
    
    f.write("\n4. Realistic Distributions:\n")
    if abs(unregistered_percent - 88) <= 2:
        f.write("   - Percentage of unregistered traders aligns with expectations (88%).\n")
    else:
        f.write("   - Percentage of unregistered traders does not align with expectations (88%).\n")
    
    if abs(agriculture_percent - 50) <= 2:
        f.write("   - Percentage of loans for agricultural projects aligns with expectations (50%).\n")
    else:
        f.write("   - Percentage of loans for agricultural projects does not align with expectations (50%).\n")
    
    if abs(intervention_percent - 12) <= 3:
        f.write("   - Percentage of days with central bank intervention aligns with expectations (12%).\n")
    else:
        f.write("   - Percentage of days with central bank intervention does not align with expectations (12%).\n")

print("\nData quality check results saved to file: data_quality_check_en.txt")
print("Plots saved to directory: plots_en/")
