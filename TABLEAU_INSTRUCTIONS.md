# 📊 Tableau Public Instructions

## Complete Guide to Create Professional Dashboards

This document provides comprehensive instructions to create and publish professional data visualizations on Tableau Public.

---

## 🎯 Project Overview

You will create **3 interactive dashboards** showcasing:
1. **Informal Market Analysis** - Trader distribution, sector analysis, risk assessment
2. **Women's Microfinance Dashboard** - Loan performance, job creation, impact metrics
3. **Liquidity Risk Dashboard** - Exchange rate trends, central bank interventions, inflation analysis

---

## 📋 Prerequisites

### 1. Install Tableau Public (Free)
- Download from: https://public.tableau.com/app/discover
- Install on your computer
- Create a free Tableau Public account

### 2. Prepare Data Files
Use the CSV files in the `tableau_data/` folder:
- `informal_market.csv` (10,000 rows)
- `womens_microfinance.csv` (600 rows)
- `liquidity_risk.csv` (1,825 rows)

---

## 🚀 Dashboard 1: Informal Market Analysis

### Step 1: Connect to Data
1. Open Tableau Public
2. Click **"Connect"** → **"Text file"**
3. Select `informal_market.csv`
4. Click **"Sheet 1"** to start

### Step 2: Create Visualizations

#### Visualization 1.1: Sector Distribution (Pie Chart)
1. Drag **Sector** to **Color**
2. Drag **Trader_ID** (Count) to **Size**
3. Change mark type to **Pie**
4. Add **Sector** to **Label**
5. Add **Trader_ID** (Count) to **Label**
6. Title: "Trader Distribution by Sector"

#### Visualization 1.2: Location Analysis (Bar Chart)
1. Create new sheet
2. Drag **Location** to **Rows**
3. Drag **Trader_ID** (Count) to **Columns**
4. Drag **Sector** to **Color**
5. Sort by count (descending)
6. Title: "Traders by Location and Sector"

#### Visualization 1.3: Risk vs Volume (Scatter Plot)
1. Create new sheet
2. Drag **Risk_Index** to **Columns**
3. Drag **Daily_Volume** to **Rows**
4. Drag **Sector** to **Color**
5. Drag **Trader_ID** (Count) to **Size**
6. Add trend line: **Analysis** → **Trend Lines** → **Show Trend Lines**
7. Title: "Trading Volume vs Risk Index"

#### Visualization 1.4: Currency Preference (Stacked Bar)
1. Create new sheet
2. Drag **Sector** to **Rows**
3. Drag **Trader_ID** (Count) to **Columns**
4. Drag **Currency_Type** to **Color**
5. Change to **Stacked bars**
6. Title: "Currency Preference by Sector"

### Step 3: Create Dashboard
1. Click **Dashboard** → **New Dashboard**
2. Set size to **Automatic** or **1200 x 800**
3. Drag all 4 sheets to dashboard
4. Arrange in 2x2 grid
5. Add title: **"Sudan Informal Market Analysis"**
6. Add filters:
   - **Sector** (show as dropdown)
   - **Location** (show as checkboxes)
   - **Is_Registered** (show as radio buttons)
7. Enable **Use as Filter** for interactive charts

---

## 💰 Dashboard 2: Women's Microfinance

### Step 1: Connect to Data
1. Click **Data** → **New Data Source**
2. Select `womens_microfinance.csv`

### Step 2: Create Visualizations

#### Visualization 2.1: Project Type Distribution (Tree Map)
1. Create new sheet
2. Drag **Project_Type** to **Label**
3. Drag **Loan_ID** (Count) to **Size**
4. Drag **Repayment_Rate** (Average) to **Color**
5. Change mark type to **Square**
6. Title: "Loans by Project Type"

#### Visualization 2.2: Loan Performance (Box Plot)
1. Create new sheet
2. Drag **Project_Type** to **Columns**
3. Drag **Repayment_Rate** to **Rows**
4. Change mark type to **Circle**
5. Add **Reference Line**: Average
6. Title: "Repayment Rate by Project Type"

#### Visualization 2.3: Job Creation Impact (Bubble Chart)
1. Create new sheet
2. Drag **Loan_Amount** to **Columns**
3. Drag **Job_Created** to **Rows**
4. Drag **Project_Type** to **Color**
5. Drag **Impact_Score** to **Size**
6. Title: "Loan Amount vs Jobs Created"

#### Visualization 2.4: KPI Cards
1. Create 4 new sheets for KPIs:
   - **Total Loans**: COUNT(Loan_ID)
   - **Avg Repayment Rate**: AVG(Repayment_Rate)
   - **Total Jobs**: SUM(Job_Created)
   - **Avg Impact Score**: AVG(Impact_Score)
2. Format as large numbers with icons

### Step 3: Create Dashboard
1. Create new dashboard
2. Add KPI cards at top
3. Add 3 visualizations below
4. Title: **"Women's Microfinance Impact Dashboard"**
5. Add filters for **Project_Type**

---

## 📉 Dashboard 3: Liquidity Risk Analysis

### Step 1: Connect to Data
1. Click **Data** → **New Data Source**
2. Select `liquidity_risk.csv`
3. Ensure **Date** field is recognized as Date type

### Step 2: Create Visualizations

#### Visualization 3.1: Exchange Rate Trends (Line Chart)
1. Create new sheet
2. Drag **Date** to **Columns** (continuous)
3. Drag **Parallel_Rate** and **Official_Rate** to **Rows**
4. Use **Dual Axis**
5. Drag **CBOS_Intervention** to **Color**
6. Title: "Exchange Rate Trends Over Time"

#### Visualization 3.2: Spread Analysis (Area Chart)
1. Create new sheet
2. Drag **Date** to **Columns**
3. Drag **Spread** to **Rows**
4. Change mark type to **Area**
5. Add **Reference Line**: Average
6. Title: "Exchange Rate Spread Over Time"

#### Visualization 3.3: Inflation Correlation (Scatter)
1. Create new sheet
2. Drag **Inflation** to **Columns**
3. Drag **Parallel_Rate** to **Rows**
4. Drag **CBOS_Intervention** to **Color**
5. Add trend line
6. Title: "Inflation vs Exchange Rate"

#### Visualization 3.4: Central Bank Impact (Box Plot)
1. Create new sheet
2. Drag **CBOS_Intervention** to **Columns**
3. Drag **Spread** to **Rows**
4. Change to **Box-and-Whisker Plot**
5. Title: "Central Bank Intervention Impact"

### Step 3: Create Dashboard
1. Create new dashboard
2. Arrange all visualizations
3. Title: **"Sudan Liquidity Risk Dashboard"**
4. Add date range filter
5. Add **CBOS_Intervention** filter

---

## 🎨 Professional Styling Tips

### Color Schemes
- **Informal Market**: Use blue-green palette
- **Microfinance**: Use warm colors (orange-yellow)
- **Liquidity Risk**: Use red-blue diverging palette

### Formatting
1. **Fonts**: 
   - Title: 16pt, Bold
   - Labels: 10pt, Regular
2. **Tooltips**: Customize to show relevant metrics
3. **Legends**: Position on right side
4. **Gridlines**: Light gray, minimal

### Best Practices
- ✅ Use consistent colors across dashboards
- ✅ Add clear titles and subtitles
- ✅ Include data source information
- ✅ Add last updated date
- ✅ Enable interactive filters
- ✅ Test on different screen sizes

---

## 📤 Publishing to Tableau Public

### Step 1: Save Workbook
1. Click **File** → **Save to Tableau Public**
2. Sign in to your Tableau Public account
3. Name: **"Sudan Finance Portfolio Analysis"**
4. Add description and tags

### Step 2: Customize Online
1. Go to your Tableau Public profile
2. Edit workbook settings:
   - **Title**: Sudan Finance Portfolio Analysis
   - **Description**: Comprehensive analysis of Sudan's financial sectors
   - **Tags**: data-analysis, finance, sudan, tableau, dashboard

### Step 3: Share
1. Get shareable link
2. Embed code for website
3. Add to your GitHub README

---

## 📊 Dashboard Specifications

### Dashboard 1: Informal Market
- **Size**: 1200 x 800 px
- **Sheets**: 4 visualizations + filters
- **Interactivity**: Click to filter, hover for details
- **Key Metrics**: 10,000 traders, 5 sectors, 5 locations

### Dashboard 2: Women's Microfinance
- **Size**: 1200 x 800 px
- **Sheets**: 4 KPIs + 3 visualizations
- **Interactivity**: Project type filter
- **Key Metrics**: 600 loans, 92% repayment, 1,504 jobs

### Dashboard 3: Liquidity Risk
- **Size**: 1200 x 800 px
- **Sheets**: 4 visualizations + date filter
- **Interactivity**: Date range, intervention filter
- **Key Metrics**: 5 years data, 39% avg spread

---

## ✅ Quality Checklist

Before publishing, verify:

- [ ] All data loaded correctly
- [ ] Visualizations display properly
- [ ] Filters work as expected
- [ ] Tooltips show relevant information
- [ ] Colors are consistent and professional
- [ ] Titles and labels are clear
- [ ] Dashboard is responsive
- [ ] No errors or warnings
- [ ] Story flows logically
- [ ] Published to Tableau Public

---

## 🔗 Useful Resources

- **Tableau Public Gallery**: https://public.tableau.com/app/discover
- **Tableau Tutorials**: https://public.tableau.com/app/learn/how-to-videos
- **Best Practices**: https://help.tableau.com/current/pro/desktop/en-us/dashboards_best_practices.htm
- **Color Palettes**: https://www.tableau.com/about/blog/2016/7/colors-upgrade-tableau-10-56782

---

## 🆘 Troubleshooting

### Issue: Data not loading
**Solution**: Verify CSV files are not corrupted, check encoding (UTF-8)

### Issue: Date field not recognized
**Solution**: Right-click field → Change Data Type → Date

### Issue: Can't publish to Tableau Public
**Solution**: 
1. Check file size (max 15GB)
2. Verify internet connection
3. Sign out and sign in again

---

**Good luck creating your professional dashboards! 📊**

*These dashboards will showcase your data visualization skills and complement your GitHub portfolio perfectly.*
