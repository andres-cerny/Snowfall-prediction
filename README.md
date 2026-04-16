# NI-SCR Homework — Snowfall Prediction

> **Course:** NI-SCR — Time Series Analysis  
> **FIT CTU Prague** · Academic Year 2025/2026  
> **Author:** Ondřej Černý (cernyo14)

---

## Overview

This project applies classical time series models and a deep learning approach to predict the **weekly average total snow depth** at Bedřichov, a measurement station in the Czech Republic. The dataset spans daily measurements from 1962 to 2023 (~22,600 observations), aggregated into weekly averages for model compatibility.

Both notebooks are uploaded with all outputs pre-run, so re-execution is not required.

---

## Repository Structure

```
Snowfall-prediction/
├── ukol1.ipynb             # Assignment 1: SARIMA, ETS, Kalman filter
├── ukol2.ipynb             # Assignment 2: LSTM neural network
├── U2BEDR01_SCE_N.csv      # Raw daily snow depth measurements (Bedřichov)
├── weekly_df.csv           # Preprocessed weekly averages
├── sarima_output.txt       # auto_arima stepwise search log
├── hyperparams.txt         # LSTM hyperparameter optimization results (round 1)
├── hyperparams2.txt        # LSTM hyperparameter optimization results (round 2)
├── tsplot.py               # Utility for time series plotting
└── requirements.txt        # Required Python packages
```

---

## Assignment 1 — Classical Time Series Models (`ukol1.ipynb`)

### Data Preprocessing
Daily measurements are aggregated into weekly averages to reduce computational load. To maintain a clean period of exactly 52 weeks per year, February 29 (leap day) and July 31 are removed from each year, yielding 364 days (52 × 7) per year with no missing observations.

### Part 1: SARIMA
ACF and PACF plots indicate the series requires one differencing (`d=1`) to achieve stationarity. The optimal model is selected via `pmdarima.auto_arima` using BIC minimization and a KPSS stationarity test:

**Best model: SARIMA(0,1,1)(1,0,0)[52]**

The model captures the strong annual seasonality well but struggles with sudden large snowfall events or rapid thaws, which are predicted with a one-week lag. Mean Absolute Error on the test set is approximately **5.3 cm**.

### Part 2: ETS
Both additive and multiplicative seasonality variants are compared using seasonal decomposition residual sum of squares and direct MSE evaluation. Despite multiplicative seasonality appearing more appropriate from the decomposition, **ETS(A,N,A)** (additive error, no trend, additive seasonality) achieves significantly lower MSE (~118) versus ETS(A,N,M) (~660) on actual measurements.

### Part 3: Structural Model with Kalman Filter
A **dynamic trend structural model** is applied, defined by observation and state equations with noise variances \(\sigma_{\varepsilon}^2\), \(\sigma_{\xi}^2\), and \(\sigma_{\zeta}^2\) tuned manually. The Kalman filter performs well for in-sample inference but is less suited for multi-step forecasting due to the non-linear nature of the snow depth series. An extended Kalman filter is identified as a potential improvement.

---

## Assignment 2 — LSTM Neural Network (`ukol2.ipynb`)

An LSTM-based model is trained on the same weekly snow depth series as a free-topic extension beyond the course content. The model uses a **lookback window of 104 weeks** (2 years) as input to predict the next week's snow depth.

### Architecture and Hyperparameter Tuning
The model consists of 1–4 stacked LSTM layers, each with 64–1024 units, followed by a single linear output layer. Hyperparameters are optimized in two rounds (results saved to `hyperparams.txt` and `hyperparams2.txt`), tuning the number of layers, units per layer, and optimizer (Adam, AdaGrad, RMSProp, NAdam).

**Best configuration: 4 LSTM layers × 256 units, NAdam optimizer**

### Results and Limitations

| Model | Train RMSE | Test RMSE |
|---|---|---|
| LSTM (unstandardized) | ~1.15 cm | ~9.42 cm |
| LSTM (standardized) | slightly higher | slightly higher |

The LSTM achieves strong in-sample fit but has limited generalization to future data, as reflected in the elevated test RMSE. Standardization of the training data did not improve performance. Identified avenues for improvement include per-layer unit tuning, learning rate scheduling, and alternative architectures such as Transformers or Temporal Convolutional Networks.

---

## Getting Started

```bash
pip install -r requirements.txt
jupyter lab ukol1.ipynb
```

> All cells are pre-run with outputs included. Re-running `ukol1.ipynb` requires significant time for the `auto_arima` search (~49 minutes as logged in `sarima_output.txt`). Re-running `ukol2.ipynb` requires a GPU for reasonable training speed.

---

## Key Libraries

| Library | Purpose |
|---|---|
| `statsmodels` | SARIMA, ETS model fitting |
| `pmdarima` | `auto_arima` stepwise order selection |
| `torch` | LSTM model definition and training |
| `pandas` / `numpy` | Data manipulation and preprocessing |
| `matplotlib` / `seaborn` | Visualization |
