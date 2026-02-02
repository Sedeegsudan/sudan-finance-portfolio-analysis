# 📊 Tableau Public Workbook Creation Guide

## Complete Step-by-Step Instructions for Creating Professional Dashboards

---

## 🎯 Overview

This guide will help you create three professional Tableau Public dashboards:
1. **Informal Market Dashboard** - Sector analysis, geographic distribution, risk assessment
2. **Women's Microfinance Dashboard** - Loan performance, job creation, impact analysis
3. **Liquidity Risk Dashboard** - Exchange rate trends, intervention analysis, inflation correlation

---

## 📥 Prerequisites

### 1. Download Tableau Public Desktop
- Visit: https://public.tableau.com/en-us/s/download
- Download and install Tableau Public Desktop (FREE)
- Sign in with your credentials:
  - Email: sedeegalkhidir@gmail.com
  - Password: SEDeeg@0999

### 2. Prepare Data Files
All CSV files are ready in the `tableau_data/` folder:
- `informal_market.csv` (10,000 records)
- `womens_microfinance.csv` (600 records)
- `liquidity_risk.csv` (1,825 records)

---

## 🎨 Dashboard 1: Informal Market Analysis

### Step 1: Connect to Data
1. Open Tableau Public Desktop
2. Click "Text file" under "Connect"
3. Navigate to `tableau_data/informal_market.csv`
4. Click "Open"

### Step 2: Create Visualizations

#### Chart 1: Sector Distribution (Pie Chart)
1. Drag `Sector` to **Color** on Marks card
2. Drag `Trader_ID` to **Size** (change to **Count**)
3. Change mark type to **Pie**
4. Add `Sector` to **Label**
5. Add `CNT(Trader_ID)` to **Label** (show percentage)
6. Title: "Trader Distribution by Sector"

#### Chart 2: Geographic Distribution (Bar Chart)
1. Create new sheet
2. Drag `Location` to **Rows**
3. Drag `Trader_ID` to **Columns** (Count)
4. Sort descending
5. Color by `Location`
6. Title: "Traders by Location"

#### Chart 3: Risk vs Volume (Scatter Plot)
1. Create new sheet
2. Drag `Daily_Volume` to **Columns**
3. Drag `Risk_Index` to **Rows**
4. Drag `Sector` to **Color**
5. Drag `Trader_ID` to **Detail**
6. Add trend line (Analytics pane)
7. Title: "Risk Index vs Daily Trading Volume"

#### Chart 4: Currency Preference (Stacked Bar)
1. Create new sheet
2. Drag `Sector` to **Rows**
3. Drag `Trader_ID` to **Columns** (Count)
4. Drag `Currency_Type` to **Color**
5. Show as **Percentage of Total**
6. Title: "Currency Preference by Sector"

#### Chart 5: Registration Status (Donut Chart)
1. Create new sheet
2. Drag `Is_Registered` to **Color**
3. Drag `Trader_ID` to **Size** (Count)
4. Change to **Pie** chart
5. Add `Is_Registered` and percentage to **Label**
6. Title: "Formal Registration Status"

### Step 3: Create Dashboard
1. Click "New Dashboard" at bottom
2. Set size to **Automatic** or **1200 x 800**
3. Drag sheets onto dashboard:
   - Top: Sector Distribution (left) + Geographic Distribution (right)
   - Middle: Risk vs Volume (full width)
   - Bottom: Currency Preference (left) + Registration Status (right)
4. Add title: "Sudan Informal Market Analysis"
5. Add filters for `Sector` and `Location` (apply to all sheets)
6. Format colors to match professional palette

---

## 💰 Dashboard 2: Women's Microfinance Analysis

### Step 1: Connect to Data
1. Click "New Data Source"
2. Connect to `womens_microfinance.csv`

### Step 2: Create Visualizations

#### Chart 1: Loan Performance by Project Type (Bar Chart)
1. Drag `Project_Type` to **Rows**
2. Drag `Repayment_Rate` to **Columns** (Average)
3. Drag `Loan_Amount` to **Color** (Average)
4. Sort by Repayment Rate descending
5. Add data labels
6. Title: "Average Repayment Rate by Project Type"

#### Chart 2: Job Creation Impact (Packed Bubbles)
1. Create new sheet
2. Drag `Project_Type` to **Color**
3. Drag `Job_Created` to **Size** (Sum)
4. Drag `Loan_ID` to **Detail**
5. Change to **Circle** marks
6. Title: "Job Creation by Project Type"

#### Chart 3: Loan Amount Distribution (Histogram)
1. Create new sheet
2. Drag `Loan_Amount` to **Columns**
3. Right-click → **Create Bins** (bin size: 500)
4. Drag `Loan_ID` to **Rows** (Count)
5. Add reference line at average
6. Title: "Loan Amount Distribution"

#### Chart 4: Impact Score vs Repayment (Scatter)
1. Create new sheet
2. Drag `Repayment_Rate` to **Columns**
3. Drag `Impact_Score` to **Rows**
4. Drag `Project_Type` to **Color**
5. Drag `Job_Created` to **Size**
6. Add trend line
7. Title: "Social Impact vs Loan Performance"

#### Chart 5: Success Rate KPI
1. Create new sheet
2. Drag `Repayment_Rate` to **Text**
3. Change to **Average**
4. Format as percentage with 1 decimal
5. Increase font size to 72
6. Add subtitle showing total loans
7. Title: "Average Repayment Rate"

### Step 3: Create Dashboard
1. Create new dashboard
2. Layout:
   - Top: KPI (center) + Job Creation (right)
   - Middle: Loan Performance (full width)
   - Bottom: Loan Distribution (left) + Impact vs Repayment (right)
3. Title: "Women's Microfinance Impact Analysis"
4. Add filters for `Project_Type`
5. Add color legend

---

## 📈 Dashboard 3: Liquidity Risk Analysis

### Step 1: Connect to Data
1. Click "New Data Source"
2. Connect to `liquidity_risk.csv`
3. Ensure `Date` is recognized as **Date** type

### Step 2: Create Visualizations

#### Chart 1: Exchange Rate Trends (Dual-Axis Line Chart)
1. Drag `Date` to **Columns** (Continuous, Month)
2. Drag `Parallel_Rate` to **Rows**
3. Drag `Official_Rate` to **Rows** (on same axis)
4. Right-click right axis → **Dual Axis**
5. Synchronize axes
6. Color `Parallel_Rate` red, `Official_Rate` blue
7. Add reference band for normal range
8. Title: "Parallel vs Official Exchange Rates"

#### Chart 2: Central Bank Intervention Impact (Box Plot)
1. Create new sheet
2. Drag `CBOS_Intervention` to **Columns**
3. Drag `Spread` to **Rows**
4. Change mark type to **Circle**
5. Add box plot (Analytics pane)
6. Color by intervention status
7. Title: "Exchange Rate Spread by Intervention Status"

#### Chart 3: Inflation Trend (Area Chart)
1. Create new sheet
2. Drag `Date` to **Columns** (Month)
3. Drag `Inflation` to **Rows**
4. Change to **Area** chart
5. Color gradient (red = high)
6. Add average reference line
7. Title: "Monthly Inflation Rate Trend"

#### Chart 4: USD Liquidity vs Spread (Scatter)
1. Create new sheet
2. Drag `USD_Liquidity` to **Columns**
3. Drag `Spread` to **Rows**
4. Drag `CBOS_Intervention` to **Color**
5. Add trend lines by intervention
6. Title: "USD Liquidity vs Exchange Rate Spread"

#### Chart 5: Volatility Heatmap (Calendar)
1. Create new sheet
2. Drag `Date` to **Columns** (Day)
3. Drag `Date` to **Rows** (Month/Year)
4. Drag `Parallel_Rate` to **Color**
5. Use diverging color palette
6. Title: "Exchange Rate Volatility Calendar"

### Step 3: Create Dashboard
1. Create new dashboard
2. Layout:
   - Top: Exchange Rate Trends (full width)
   - Middle: Intervention Impact (left) + Inflation Trend (right)
   - Bottom: Liquidity vs Spread (left) + Volatility Heatmap (right)
3. Title: "Sudan Liquidity Risk Dashboard"
4. Add date range filter (apply to all)
5. Add intervention filter

---

## 🎨 Professional Formatting Tips

### Color Palette
Use consistent colors across all dashboards:
- **Primary**: #1f77b4 (Blue)
- **Secondary**: #ff7f0e (Orange)
- **Success**: #2ca02c (Green)
- **Warning**: #d62728 (Red)
- **Neutral**: #7f7f7f (Gray)

### Typography
- **Dashboard Title**: Tableau Bold, 24pt
- **Chart Titles**: Tableau Medium, 14pt
- **Labels**: Tableau Book, 10pt
- **KPIs**: Tableau Bold, 48-72pt

### Layout Best Practices
1. Use consistent spacing (10-15px)
2. Align elements to grid
3. Group related visualizations
4. Add white space between sections
5. Use containers for better organization

---

## 📤 Publishing to Tableau Public

### Step 1: Save Workbook
1. File → Save to Tableau Public As...
2. Sign in if prompted
3. Name: "Sudan Finance Portfolio Analysis"
4. Click "Save"

### Step 2: Verify Upload
1. Go to: https://public.tableau.com/app/profile/sedeegsudan
2. Verify all three dashboards are visible
3. Check that data loaded correctly
4. Test interactivity (filters, tooltips)

### Step 3: Get Shareable Links
1. Click on each dashboard
2. Click "Share" button
3. Copy the public URL
4. Add URLs to GitHub README

---

## 🔗 Integration with GitHub

### Update README.md
Add this section to your GitHub README:

```markdown
## 📊 Tableau Public Dashboards

Explore interactive visualizations:

1. **[Informal Market Dashboard](YOUR_TABLEAU_LINK_1)**
   - Sector distribution and geographic analysis
   - Risk assessment and currency preferences
   
2. **[Women's Microfinance Dashboard](YOUR_TABLEAU_LINK_2)**
   - Loan performance metrics
   - Job creation and social impact analysis
   
3. **[Liquidity Risk Dashboard](YOUR_TABLEAU_LINK_3)**
   - Exchange rate trends and volatility
   - Central bank intervention analysis
```

---

## ✅ Quality Checklist

Before publishing, verify:
- [ ] All data loaded correctly
- [ ] Charts display properly
- [ ] Filters work across sheets
- [ ] Tooltips show relevant information
- [ ] Colors are consistent
- [ ] Titles are clear and descriptive
- [ ] No data quality issues visible
- [ ] Dashboard is responsive
- [ ] All text is readable
- [ ] Professional appearance

---

## 🎯 Expected Results

### Informal Market Dashboard
- **Insights**: Sector distribution, geographic concentration, risk patterns
- **Interactivity**: Filter by sector and location
- **Key Metrics**: 10,000 traders, 88% unregistered, 60% prefer USD

### Women's Microfinance Dashboard
- **Insights**: Loan performance, job creation, social impact
- **Interactivity**: Filter by project type
- **Key Metrics**: 92% repayment rate, 1,504 jobs created, $2,758 avg loan

### Liquidity Risk Dashboard
- **Insights**: Exchange rate volatility, intervention effectiveness
- **Interactivity**: Date range and intervention filters
- **Key Metrics**: 300-850 SDG/USD range, 39% avg spread, 15% intervention days

---

## 💡 Pro Tips

1. **Use Calculated Fields** for advanced metrics:
   ```
   // Default Rate
   IF [Repayment_Rate] < 90 THEN "Default" ELSE "Performing" END
   ```

2. **Add Parameters** for dynamic analysis:
   ```
   // Risk Threshold Parameter
   Create parameter: Risk_Threshold (1-10)
   Use in filter: [Risk_Index] >= [Risk_Threshold]
   ```

3. **Create Sets** for segmentation:
   ```
   // High Volume Traders
   Top 10 by Daily_Volume
   ```

4. **Use LOD Expressions** for complex calculations:
   ```
   // Average by Sector
   { FIXED [Sector] : AVG([Daily_Volume]) }
   ```

---

## 🆘 Troubleshooting

### Issue: Data not loading
- **Solution**: Check CSV file encoding (UTF-8)
- Verify no special characters in file names

### Issue: Charts not displaying
- **Solution**: Check data types (Date, Number, String)
- Refresh data source

### Issue: Filters not working
- **Solution**: Apply filter to all worksheets
- Check filter settings (include/exclude)

### Issue: Poor performance
- **Solution**: Use data extracts instead of live connection
- Limit number of marks (< 10,000 per chart)

---

## 📚 Additional Resources

- [Tableau Public Gallery](https://public.tableau.com/app/discover)
- [Tableau Training Videos](https://public.tableau.com/en-us/s/resources)
- [Tableau Community Forums](https://community.tableau.com/)
- [Best Practices Guide](https://help.tableau.com/current/pro/desktop/en-us/best_practices.htm)

---

## 🎓 Learning Path

1. **Beginner**: Follow this guide step-by-step
2. **Intermediate**: Customize colors, add calculated fields
3. **Advanced**: Create parameters, use LOD expressions, add animations

---

## ✨ Final Notes

This project demonstrates:
- ✅ Professional data visualization skills
- ✅ Interactive dashboard design
- ✅ Data storytelling abilities
- ✅ Technical proficiency with Tableau
- ✅ Understanding of financial data analysis

**Estimated Time**: 2-3 hours for all three dashboards

**Difficulty**: Intermediate

**Result**: Portfolio-ready professional dashboards

---

Good luck! 🚀

For questions or issues, refer to the Tableau Community or create an issue in the GitHub repository.
