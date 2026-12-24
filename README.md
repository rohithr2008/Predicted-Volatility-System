# SPY Predictive Volatility Forecasting System
A quantitative finance project to compare statistical models for forecasting the next 5 trading days of S&P 500 ETF (SPY) realized variance using historical market data and VIX information.

Side Note: The formatting of this repository is unconventional as reformatting the data into folders resulted in multiple bugs when trying to access them.

# Overview
This project investigates how increasing the complexity of a forecasting model and incorporating implied volatility information from the CBOE Volatility Index (VIX) improves short-term realized variance forecasts compared to models that only intake SPY returns. It also investigates how these forecasts perform during different volatility regimes.

The five forecasting models that were implemented are:

- **Persistence**: Uses recent realized variance as the forecast baseline.

- **EWMA**: Estimates conditional variance using exponentially weighted historical squared returns.

- **GARCH(1,1)**: Models volatility clustering and conditional variance dynamics.

- **HAR**: Uses daily, weekly, and monthly realized variance components.

- **HAR-X**: Extends HAR with VIX-derived implied variance information.

# Methodology

- **Data**: Daily SPY and VIX OHLC market data pulled from 2005-2026.
- **Target**: Average squared SPY log returns over the next five trading days.

$$[Y_t=\frac{1}{5}\sum_{j=1}^{5}r_{t+j}^{2}]$$

- **Backtesting**: Expanding-window evaluation using out-of-sample data from 2015-2026 along with annual model refitting.

- **Leakage Prevention**: Training observations with overlapped target windows were cleaned at each test boundary.

- **Evaluation**: Root Mean Squared Error **(RMSE)**, Quasi-Likelihood **(QLIKE)**, and HAC-robust forecast loss were comparison metrics.

# Results
Aggregate out-of-sample performance (2015-2026):

| Model | RMSE | QLIKE |
|---|---:|---:|
| Persistence | 0.00032293 | 1.08788 |
| HAR | 0.00029891 | 0.49348 |
| **HAR-X** | **0.00028045** | **0.40494** |

Lower values indicate better forecasting performance.

### Forecast Performance

![Actual vs Forecasted Variance](results/harx_forecast.png)

### Performance Across Volatility Regimes

| Regime | Model | RMSE | QLIKE |
|---|---|---:|---:|
| High | Persistence | 0.000629 | 2.3112 |
| High | HAR | 0.000585 | 0.6696 |
| High | **HAR-X** | **0.000551** | **0.6113** |
| Low | Persistence | 0.000085 | 0.6799 |
| Low | HAR | 0.000070 | 0.4348 |
| Low | **HAR-X** | **0.000059** | **0.3361** |

Key Findings: 

- HAR-X had the lowest RMSE in 10 out of 12 years.

- HAR-X had the lowest QLIKE in 11 out of 12 years.

- It's QLIKE improvement was found statistically significant under HAC-robust inference. It's RMSE improvement was found not statistically significant at the 5% level.

- HAR-X performed the best in both high and low volatility regimes.


# Technologies
Python · NumPy · pandas · yfinance · statsmodels · arch · matplotlib

# Limitations
- Evaluation is limited to SPY and historical market data

- Forecast accuracy does not imply trading profitability

# Reproduction
Clone the repository.

Install dependencies using pip install -r requirements.txt.

Run the notebooks in the documented order.

Follow the data-loading instructions to reproduce the forecasts and evaluation results.