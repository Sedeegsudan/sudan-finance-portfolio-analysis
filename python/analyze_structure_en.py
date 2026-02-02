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
print(f"Analyzing file: {excel_file}")

# Read the three worksheets
informal_market = pd.read_excel(excel_file, sheet_name='Informal_Market')
microfinance = pd.read_excel(excel_file, sheet_name='Womens_Microfinance')
liquidity_risk = pd.read_excel(excel_file, sheet_name='Liquidity_Risk')

# Create plots directory if it doesn't exist
if not os.path.exists('plots_en'):
    os.makedirs('plots_en')

# Data structure analysis
print("\n=== Data Structure Analysis ===")

# 1. Informal Market
print("\n1. Informal Market Sheet:")
print(f"Number of rows: {informal_market.shape[0]}")
print(f"Number of columns: {informal_market.shape[1]}")
print("Columns:")
for col in informal_market.columns:
    print(f"  - {col}: {informal_market[col].dtype}")

# 2. Women's Microfinance
print("\n2. Women's Microfinance Sheet:")
print(f"Number of rows: {microfinance.shape[0]}")
print(f"Number of columns: {microfinance.shape[1]}")
print("Columns:")
for col in microfinance.columns:
    print(f"  - {col}: {microfinance[col].dtype}")

# 3. Liquidity Risk
print("\n3. Liquidity Risk Sheet:")
print(f"Number of rows: {liquidity_risk.shape[0]}")
print(f"Number of columns: {liquidity_risk.shape[1]}")
print("Columns:")
for col in liquidity_risk.columns:
    print(f"  - {col}: {liquidity_risk[col].dtype}")

# Initial descriptive statistics
print("\n=== Initial Descriptive Statistics ===")

# 1. Informal Market
print("\n1. Informal Market Statistics:")
informal_stats = informal_market.describe().round(2)
print(informal_stats)

# Sector distribution
sector_counts = informal_market['Sector'].value_counts()
print("\nSector Distribution:")
for sector, count in sector_counts.items():
    print(f"  - {sector}: {count} ({count/len(informal_market)*100:.1f}%)")

# Location distribution
location_counts = informal_market['Location'].value_counts()
print("\nLocation Distribution:")
for location, count in location_counts.items():
    print(f"  - {location}: {count} ({count/len(informal_market)*100:.1f}%)")

# 2. Women's Microfinance
print("\n2. Women's Microfinance Statistics:")
microfinance_stats = microfinance.describe().round(2)
print(microfinance_stats)

# Project type distribution
project_counts = microfinance['Project_Type'].value_counts()
print("\nProject Type Distribution:")
for project, count in project_counts.items():
    print(f"  - {project}: {count} ({count/len(microfinance)*100:.1f}%)")

# 3. Liquidity Risk
print("\n3. Liquidity Risk Statistics:")
liquidity_stats = liquidity_risk.describe().round(2)
print(liquidity_stats)

# Convert date column to datetime if not already
if not pd.api.types.is_datetime64_any_dtype(liquidity_risk['Date']):
    liquidity_risk['Date'] = pd.to_datetime(liquidity_risk['Date'])

# Central Bank intervention distribution
intervention_counts = liquidity_risk['CBOS_Intervention'].value_counts()
print("\nCentral Bank Intervention Distribution:")
for intervention, count in intervention_counts.items():
    print(f"  - {intervention}: {count} ({count/len(liquidity_risk)*100:.1f}%)")

# Save results to text file
with open('data_structure_analysis_en.txt', 'w', encoding='utf-8') as f:
    f.write("=== Data Structure Analysis for Three Projects Portfolio ===\n\n")
    
    f.write("1. Informal Market Sheet:\n")
    f.write(f"Number of rows: {informal_market.shape[0]}\n")
    f.write(f"Number of columns: {informal_market.shape[1]}\n")
    f.write("Columns:\n")
    for col in informal_market.columns:
        f.write(f"  - {col}: {informal_market[col].dtype}\n")
    
    f.write("\n2. Women's Microfinance Sheet:\n")
    f.write(f"Number of rows: {microfinance.shape[0]}\n")
    f.write(f"Number of columns: {microfinance.shape[1]}\n")
    f.write("Columns:\n")
    for col in microfinance.columns:
        f.write(f"  - {col}: {microfinance[col].dtype}\n")
    
    f.write("\n3. Liquidity Risk Sheet:\n")
    f.write(f"Number of rows: {liquidity_risk.shape[0]}\n")
    f.write(f"Number of columns: {liquidity_risk.shape[1]}\n")
    f.write("Columns:\n")
    for col in liquidity_risk.columns:
        f.write(f"  - {col}: {liquidity_risk[col].dtype}\n")
    
    f.write("\n=== Initial Descriptive Statistics ===\n")
    
    f.write("\n1. Informal Market Statistics:\n")
    f.write(informal_stats.to_string())
    
    f.write("\n\nSector Distribution:\n")
    for sector, count in sector_counts.items():
        f.write(f"  - {sector}: {count} ({count/len(informal_market)*100:.1f}%)\n")
    
    f.write("\nLocation Distribution:\n")
    for location, count in location_counts.items():
        f.write(f"  - {location}: {count} ({count/len(informal_market)*100:.1f}%)\n")
    
    f.write("\n2. Women's Microfinance Statistics:\n")
    f.write(microfinance_stats.to_string())
    
    f.write("\n\nProject Type Distribution:\n")
    for project, count in project_counts.items():
        f.write(f"  - {project}: {count} ({count/len(microfinance)*100:.1f}%)\n")
    
    f.write("\n3. Liquidity Risk Statistics:\n")
    f.write(liquidity_stats.to_string())
    
    f.write("\n\nCentral Bank Intervention Distribution:\n")
    for intervention, count in intervention_counts.items():
        f.write(f"  - {intervention}: {count} ({count/len(liquidity_risk)*100:.1f}%)\n")

print("\nData structure analysis saved to file: data_structure_analysis_en.txt")
