# Research Design

## 1. Research Problem

Investigate whether cross-asset market information
provides useful predictive information for SPY.

## 2. Research Universe

| Asset | Symbol | Source |
|---|---|---|
| US Equity | SPY | Yahoo Finance |
| US Treasury Bonds | TLT | Yahoo Finance |
| Gold | GLD | Yahoo Finance |
| Market Volatility | ^VIX | Yahoo Finance |
| US 10-Year Yield | DGS10 | FRED |

## 3. Research Period

- Start Date: 2015-01-01
- End Date: Latest valid observation
- Frequency: Daily
- Primary Calendar: SPY trading sessions

## 4. Research Hypotheses

H01: SPY returns and changes in VIX are generally
negatively correlated.

H02: Rising Treasury yields generally put downward
pressure on TLT prices.

H03: GLD may provide diversification benefits.

H04: Cross-asset correlations vary across market regimes.

H05: Cross-asset features may improve predictive
performance.

H06: Statistical predictability does not necessarily
translate into economic profitability.

## 5. Data Engineering Standards

- Raw Data Immutability
- Data Quality
- Data Integrity
- Data Lineage
- Missing Value Validation
- Duplicate Detection
- Point-in-Time Data Availability

## 6. Machine Learning Design

- Target Asset: SPY
- Task: Binary Classification
- Classes: Buy / No Buy
- Proposed Horizon: Next trading session
- Entry: Next-session open
- Exit: Next-session close
- Positive Class: Return exceeds estimated trading costs

## 7. Research Validation

- Chronological Train/Test Split
- Out-of-Sample Testing
- Walk-Forward Validation
- Baseline Model Comparison
- Avoid Look-Ahead Bias
- Avoid Data Leakage
- Transaction Cost Analysis
- Risk-Adjusted Performance

## 8. Research Limitations

- Free data source limitations
- Historical data revisions
- Different market calendars
- Data publication delays
- Non-stationary financial relationships

## 9. Development Environment

- Operating System: Windows
- IDE: Visual Studio Code
- Python: 3.14.8
- Environment: .venv
- Database: MySQL
- Version Control: Git

## 10. Research Status

PHASE 01 - Project Foundation

Research hypotheses have not yet been tested.

No empirical results have been generated.