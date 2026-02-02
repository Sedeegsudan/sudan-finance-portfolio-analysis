# 📊 Sudan Finance Portfolio Analysis

A comprehensive data analysis project examining three key financial sectors in Sudan: Informal Market, Women's Microfinance, and Liquidity Risk. This project demonstrates professional data analysis skills using Excel, SQL, Python, and Tableau.

## 🎯 Project Overview

This portfolio showcases advanced data analysis capabilities through:
- **10,000** informal market trader records
- **600** women's microfinance loans
- **1,825** days of liquidity risk data (5 years)

### Key Insights

- **Informal Market**: 88% of traders operate unregistered, with USD preferred by 60% of traders
- **Women's Microfinance**: 92% average repayment rate, creating 1,504 jobs
- **Liquidity Risk**: Parallel exchange rate volatility (300-850 SDG/USD) with limited central bank intervention impact

## 📁 Project Structure

```
sudan-finance-portfolio/
├── data/
│   ├── Sudan_Finance_Portfolio_EN.xlsx    # Main Excel dataset
│   └── sudan_finance_portfolio.db         # SQLite database
├── sql/
│   └── sql_queries.sql                    # Professional SQL queries
├── python/
│   ├── generate_data_en.py                # Data generation script
│   ├── analyze_structure_en.py            # Structural analysis
│   ├── validate_data_quality_en.py        # Data quality validation
│   └── prepare_report_en.py               # Report generation
├── reports/
│   ├── final_analysis_report_en.md        # Comprehensive analysis report
│   ├── data_structure_analysis_en.txt     # Data structure documentation
│   └── data_quality_check_en.txt          # Quality assurance report
├── visualizations/
│   └── plots_en/                          # All visualization charts
└── README.md                              # Project documentation
```

## 🛠️ Technologies & Tools

### Data Analysis
- **Excel**: Data organization, pivot tables, conditional formatting
- **SQL**: Complex queries, aggregations, joins, window functions
- **Python**: pandas, numpy, matplotlib, seaborn, sqlalchemy
- **Tableau Public**: Interactive dashboards and visualizations

### Skills Demonstrated
- ✅ Data cleaning and validation
- ✅ Exploratory data analysis (EDA)
- ✅ Statistical analysis and correlation studies
- ✅ Database design and SQL optimization
- ✅ Data visualization and storytelling
- ✅ Professional reporting and documentation

## 📊 Dataset Description

### 1. Informal Market (10,000 records)
| Column | Description | Type |
|--------|-------------|------|
| Trader_ID | Unique trader identifier | String |
| Location | Operating region (Bahri, Omdurman, Khartoum, North, South) | String |
| Sector | Business sector (Agriculture, Trade, Services, Handicrafts, Transportation) | String |
| Daily_Volume | Daily trading volume in USD | Float |
| Risk_Index | Risk assessment score (1-10) | Integer |
| Currency_Type | Preferred currency (USD, SDG, Mixed) | String |
| Is_Registered | Formal registration status | Boolean |

### 2. Women's Microfinance (600 records)
| Column | Description | Type |
|--------|-------------|------|
| Loan_ID | Unique loan identifier | String |
| Borrower_ID | Borrower identifier | String |
| Project_Type | Project category | String |
| Loan_Amount | Loan amount in USD | Float |
| Repayment_Rate | Repayment percentage | Float |
| Job_Created | Number of jobs generated | Integer |
| Impact_Score | Social impact score (60-98) | Integer |

### 3. Liquidity Risk (1,825 records)
| Column | Description | Type |
|--------|-------------|------|
| Date | Date of observation | Date |
| Parallel_Rate | Parallel market exchange rate (SDG/USD) | Float |
| Official_Rate | Official exchange rate (SDG/USD) | Float |
| Inflation | Monthly inflation rate (%) | Float |
| USD_Liquidity | USD liquidity in millions | Float |
| CBOS_Intervention | Central bank intervention flag | Boolean |
| Spread | Exchange rate spread (%) | Float |

## 🔍 Key SQL Queries

### Top Traders by Volume
```sql
SELECT Trader_ID, Location, Sector, Daily_Volume, Risk_Index
FROM informal_market
ORDER BY Daily_Volume DESC
LIMIT 10;
```

### Loan Performance by Project Type
```sql
SELECT Project_Type,
       COUNT(*) as Loan_Count,
       ROUND(AVG(Loan_Amount), 2) as Avg_Loan_Amount,
       ROUND(AVG(Repayment_Rate), 2) as Avg_Repayment_Rate,
       SUM(Job_Created) as Total_Jobs_Created
FROM womens_microfinance
GROUP BY Project_Type
ORDER BY Avg_Repayment_Rate DESC;
```

### Central Bank Intervention Impact
```sql
SELECT CBOS_Intervention,
       COUNT(*) as Days_Count,
       ROUND(AVG(Spread), 2) as Avg_Spread,
       ROUND(AVG(USD_Liquidity), 2) as Avg_USD_Liquidity
FROM liquidity_risk
GROUP BY CBOS_Intervention;
```

## 📈 Key Findings

### Informal Market
- **Trade sector dominance**: 38.9% of all traders
- **Agriculture potential**: 29.6% of traders with high trading volumes
- **Registration gap**: Only 12% of traders are formally registered
- **Currency preference**: 60% prefer USD, indicating low confidence in local currency

### Women's Microfinance
- **High success rate**: 92% average repayment rate
- **Job creation**: Average 2.5 jobs per loan, totaling 1,504 jobs
- **Agricultural focus**: 48% of loans support agricultural projects
- **Low default rate**: Only 39% of loans have repayment rates below 90%

### Liquidity Risk
- **High volatility**: Parallel rate ranges from 300 to 850 SDG/USD
- **Limited intervention**: Central bank interventions occur only 15% of days
- **Spread persistence**: Average 39% spread between parallel and official rates
- **Intervention paradox**: Central bank actions correlate with higher spreads

## 🎨 Visualizations

### Informal Market
![Sector Distribution](visualizations/plots_en/informal_sector_distribution.png)
![Location Distribution](visualizations/plots_en/informal_location_distribution.png)

### Women's Microfinance
![Project Distribution](visualizations/plots_en/microfinance_project_distribution.png)
![Loan vs Repayment](visualizations/plots_en/microfinance_loan_repayment.png)

### Liquidity Risk
![Exchange Rate Trends](visualizations/plots_en/liquidity_exchange_rate_trend.png)
![Annual Spread](visualizations/plots_en/liquidity_yearly_spread.png)

## 💡 Recommendations

### 1. Informal Market Development
- Simplify registration procedures to increase formal participation from 12% to 30%
- Target agriculture sector for growth initiatives given high trading volumes
- Develop USD-SDG hedging mechanisms to reduce currency risk

### 2. Microfinance Program Enhancement
- Expand agricultural lending given 92% average repayment rate
- Increase loan sizes for high-impact projects (>3 jobs created)
- Replicate successful models across additional regions

### 3. Liquidity Risk Management
- Reevaluate central bank intervention strategies (currently showing negative correlation)
- Increase USD liquidity reserves to stabilize parallel market rates
- Implement inflation-targeting policies to reduce exchange rate volatility

## 🚀 Getting Started

### Prerequisites
```bash
# Python packages
pip install pandas numpy matplotlib seaborn sqlalchemy openpyxl

# Database
sqlite3
```

### Running the Analysis
```bash
# 1. Generate the database
python3 create_sql_database.py

# 2. Run structural analysis
python3 analyze_structure_en.py

# 3. Validate data quality
python3 validate_data_quality_en.py

# 4. Generate final report
python3 prepare_report_en.py
```

### Querying the Database
```bash
# Open SQLite database
sqlite3 sudan_finance_portfolio.db

# Run sample queries
.read sql_queries.sql
```

## 📊 Tableau Public Dashboard

Interactive visualizations available on Tableau Public:
- **Informal Market Dashboard**: Sector analysis, geographic distribution, risk assessment
- **Microfinance Dashboard**: Loan performance, job creation metrics, impact analysis
- **Liquidity Risk Dashboard**: Exchange rate trends, intervention analysis, inflation correlation

🔗 [View Live Dashboards on Tableau Public](#) *(Link will be added after publication)*

## 📝 Methodology

### Data Generation
Synthetic data generated using realistic distributions:
- **Lognormal distribution** for trading volumes and loan amounts
- **Uniform distribution** for exchange rates within observed ranges
- **Probabilistic sampling** for categorical variables based on real-world proportions

### Data Quality Assurance
- ✅ Zero missing values across all datasets
- ✅ Outlier detection using IQR method
- ✅ Logical relationship validation (e.g., inverse correlation between volume and risk)
- ✅ Realistic distribution checks (e.g., 88% unregistered traders)

### Analysis Techniques
- **Descriptive statistics**: Mean, median, standard deviation, quartiles
- **Correlation analysis**: Pearson correlation for continuous variables
- **Group comparisons**: ANOVA and t-tests for categorical differences
- **Time series analysis**: Trend identification and seasonal decomposition

## 🤝 Connect

**Data Analyst | Financial Analysis Specialist**

- 💼 [LinkedIn](#)
- 📧 [Email](#)
- 🌐 [Portfolio](#)
- 📊 [Tableau Public](#)

## 📄 License

This project is for portfolio demonstration purposes. The data is synthetically generated and does not represent actual financial records.

## 🙏 Acknowledgments

- Data analysis methodologies inspired by industry best practices
- Visualization design principles from Edward Tufte and Stephen Few
- SQL optimization techniques from "SQL Performance Explained" by Markus Winand

---

⭐ **If you find this project helpful, please consider giving it a star!**

*Last updated: February 2026*
