# CSE Manufacturing Equity Return Forecasting

### Machine Learning | Quantitative Finance | Financial Time Series | Equity Research

An end-to-end quantitative research project exploring machine learning approaches for forecasting equity returns of manufacturing-sector companies listed on the **Colombo Stock Exchange (CSE), Sri Lanka**.

The project combines historical market data, financial indicators, technical features and machine learning models to investigate the predictability of equity returns across multiple investment horizons.

---

## Project Overview

Financial markets are inherently complex, influenced by economic conditions, company fundamentals, investor sentiment and market dynamics.

This project investigates whether historical market behaviour and engineered financial features can provide predictive signals for future equity returns among manufacturing-sector companies listed on the Colombo Stock Exchange.

Rather than relying solely on historical price movements, the research explores multiple machine learning algorithms, feature engineering techniques and chronological validation strategies to evaluate predictive performance.

### Key Objectives

- Develop a structured financial dataset covering selected CSE manufacturing-sector equities.
- Engineer meaningful financial and technical indicators.
- Forecast future equity returns across multiple investment horizons.
- Compare traditional machine learning and ensemble learning algorithms.
- Evaluate model generalisation using time-aware validation.
- Investigate the practical applicability of predictive signals through backtesting.

---

## Project Dataset

| Attribute | Details |
|---|---|
| Market | Colombo Stock Exchange (CSE) |
| Sector | Manufacturing |
| Number of Companies | 22 |
| Observations | 31,748 |
| Dataset Features | 53 |
| Historical Period | May 2020 – July 2026 |
| Prediction Horizons | 3, 6 and 12 months |
| Problem Type | Financial Time Series Regression / Directional Prediction |

The dataset combines historical equity market information and engineered financial features to investigate future return behaviour.

*Note: The dataset and company-level information will be shared subject to applicable data licensing and availability restrictions.*

---

## Methodology

### 1. Data Collection and Preprocessing

- Historical equity market data collection.
- Data consolidation across selected manufacturing companies.
- Missing-value treatment and data quality checks.
- Chronological alignment of observations.
- Preparation of multi-horizon prediction targets.

### 2. Feature Engineering

Financial and technical features are developed to capture different dimensions of market behaviour.

Areas explored include:

- Historical price and return characteristics.
- Moving averages and trend indicators.
- Volatility and momentum measures.
- Trading activity and volume-related features.
- Lagged financial variables.
- Rolling statistical indicators.

### 3. Target Variable Construction

Future equity returns are investigated across three investment horizons:

- **3-Month Returns**
- **6-Month Returns**
- **12-Month Returns**

The objective is to assess whether historical information contains meaningful predictive signals over different investment periods.

### 4. Machine Learning Models

Multiple machine learning algorithms are investigated and compared.

| Model | Category |
|---|---|
| Random Forest | Ensemble Learning |
| Extra Trees | Ensemble Learning |
| XGBoost | Gradient Boosting |
| LightGBM | Gradient Boosting |
| CatBoost | Gradient Boosting |
| LSTM | Deep Learning |
| SARIMAX | Statistical Time Series |

Model selection and evaluation focus on predictive consistency, generalisation and suitability for financial time series.

---

## Model Evaluation

Financial prediction requires careful evaluation because conventional random train-test splitting can introduce temporal leakage.

The evaluation framework prioritises:

- Chronological train-test separation.
- Time-aware validation.
- Prevention of future information leakage.
- Comparison across different prediction horizons.
- Evaluation of regression and directional prediction performance.
- Benchmark comparisons.

### Evaluation Metrics

**Regression**
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

**Directional Prediction**
- Directional Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC (where applicable)

**Investment Strategy Evaluation**
- Cumulative Returns
- Sharpe Ratio
- Maximum Drawdown
- Benchmark-relative Performance
- Transaction Cost Analysis

---

## Backtesting and Investment Strategy

Beyond statistical prediction performance, the project explores whether model-generated signals can translate into meaningful investment outcomes.

The backtesting framework is intended to investigate:

- Model-driven investment signals.
- Multi-period investment performance.
- Benchmark comparisons.
- Transaction costs and trading assumptions.
- Risk-adjusted performance.
- Drawdown characteristics.

The distinction between predictive accuracy and actual investment profitability is an important consideration throughout this research.

---


---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Visualisation | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Gradient Boosting | XGBoost, LightGBM, CatBoost |
| Deep Learning | TensorFlow / Keras or PyTorch |
| Statistical Modelling | Statsmodels |
| Development | Jupyter Notebook, Git |

---

## Key Research Questions

1. Can historical market data provide useful predictive signals for CSE manufacturing equities?
2. Which machine learning algorithms perform most consistently across different forecasting horizons?
3. How does predictive performance vary between short-, medium- and long-term investment horizons?
4. Which financial and technical features contribute most to predictive performance?
5. Do model-generated signals demonstrate practical value after accounting for transaction costs and investment risk?

---

## Limitations and Considerations

- Financial markets exhibit changing statistical relationships and non-stationary behaviour.
- Historical predictive performance does not guarantee future performance.
- Low-liquidity equities may introduce additional execution and price-discovery challenges.
- Model performance can vary considerably across companies and forecasting horizons.
- Transaction costs, market liquidity and realistic trading constraints must be considered when interpreting backtesting results.

This project is intended for quantitative research and educational purposes, not as investment advice.

---

## Author

**Trevin Rodrigo**

Data Scientist | Financial Machine Learning | Quantitative Finance | Applied AI

- GitHub: [@Trevin07](https://github.com/Trevin07)
- LinkedIn: [Trevin Rodrigo](https://www.linkedin.com/in/trevin-rodrigo/)

---

*Exploring the intersection of financial markets, statistical learning and machine intelligence.*
