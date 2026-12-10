# Statistical Baselines

## 1. Model Overview

### 1.1 Seasonal Naive

The Seasonal Naive method is a simple statistical forecasting technique that predicts future values using the most recent historical observation from the corresponding seasonal position. It is particularly suitable for time series with stable seasonal patterns.

### 1.2 AutoETS

AutoETS is a statistical forecasting algorithm that automatically selects the most appropriate ETS model for a given time series by estimating the parameters of candidate models through maximum likelihood estimation (MLE) and comparing them using an information criterion, typically the AICc.
## 2. Mathematical Formulation

### 2.1 Seasonal Naive

From a mathematical standpoint we define the Seasonal Naïve model as:

$$
\hat{y}_{T+h|T}=y_{T+h-m(k+1)}
$$

where:

- $T$ is the forecast origin.
- $h$ is the forecast step.
- $m$ is the seasonal period.
- $k = \left\lfloor \frac{h-1}{m} \right\rfloor$
  is the number of complete seasonal cycles preceding
  forecast step $h$.
- $\hat{y}_{T+h|T}$ is the forecast for time $T+h$
  made at forecast origin $T$.

### 2.2 AutoETS

Unlike individual ETS models, AutoETS does not rely on a single forecasting equation. Instead, it estimates the parameters of candidate ETS models and selects the admissible model that minimizes the corrected Akaike Information Criterion (AICc).

$$
\mathrm{AIC}=-2\log(L)+2k
$$

$$
\mathrm{AICc}=\mathrm{AIC}+
\frac{2k(k+1)}{T-k-1}
$$

where:

- $L$ is the maximized likelihood.
- $k$ is the number of estimated parameters and initial states,
  including the residual variance.
- $T$ is the number of observations used for model estimation.
## 3. Inputs

| Input | Seasonal Naive | AutoETS | AutoARIMA |
| --- | --- | --- | --- |
| Historical target series | Yes | Yes | Yes |
| Past covariates | No | No | No* |
| Known future covariates | No | No | No* |
| Static covariates | No | No | No* |
| Textual information | No | No | No |
| Forecast horizon | User-defined | User-defined | User-defined |

*AutoARIMA supports exogenous regressors, but they are excluded
from the univariate baseline configuration and evaluated separately.

All three statistical baselines support point forecasts and prediction intervals.

## 4. Forecast Horizon and Supported Frequencies

| Characteristic | Seasonal Naive | AutoETS | AutoARIMA |
| --- | --- | --- | --- |
| Forecast horizon | User-defined | User-defined | User-defined |
| Maximum forecast horizon | No documented fixed limit | No documented fixed limit | No documented fixed limit |
| Supported frequencies | Regular frequencies | Regular frequencies | Regular frequencies |
| Seasonal period | User-defined | User-defined | User-defined |
| Seasonality support | Repetition of the last seasonal cycle | Automatic selection of seasonal components | Automatic selection of seasonal ARIMA orders |

### 4.1 Experimental Configuration

| Parameter | Seasonal Naive | AutoETS | AutoARIMA |
| --- | --- | --- | --- |
| Dataset | M5 | M5 | M5 |
| Frequency | Weekly | Weekly | Weekly |
| Forecast horizon | 8 weeks | 8 weeks | 8 weeks |
| Forecast origins per series | 8 | 8 | 8 |
| Seasonal period | 52 | 52 | 52 |
| Prediction interval | 80% | 80% | 80% |
| Experimental variant | Without covariates | Without covariates | Without covariates |
| Hardware | CPU | CPU | CPU |

The seasonal period of 52 weeks is a provisional experimental
choice, subject to feasibility and numerical stability checks.

## 5. Software and Hardware Requirements

Section under construction
## 6. Licensing 
### Common licensing information

- **Code license:** Apache License 2.0.
- **Commercial use:** Permitted, subject to license terms.
- **Weights license:** Not applicable.
- **Source:** [Official LICENSE](https://github.com/Nixtla/statsforecast/blob/main/LICENSE)
- **Accessed:** 2026-12-09.

## 7. CPU Benchmark

| Characteristic | Seasonal Naive | AutoETS | AutoARIMA |
| --- | --- | --- | --- |
| Number of forecasts | 100 | 100 | 100 |
| Forecast horizon | 8 weeks | 8 weeks | 8 weeks |
| Total execution time (s) | Pending | Pending | Pending |
| Average time per forecast (s) | Pending | Pending | Pending |
| Issues encountered | Pending | Pending | Pending |

Pending experimental verification.
## 8. Limitations and known issues 
### 8.1 Seasonal Naive
The Seasonal Naive method cannot extrapolate long-term trends or anticipate changes in seasonal patterns. It is also sensitive to calendar misalignment, particularly when annual seasonality is approximated using a 52-week period. Furthermore, it cannot incorporate known future covariates or textual information.

### 8.2 AutoETS

The main limitations of AutoETS are its inability to incorporate exogenous regressors, its limited ability to account for moving holidays, and the computational and statistical challenges associated with long seasonal periods.

## 9. Relevance to the Research

Seasonal Naive, AutoETS, and AutoARIMA serve as mandatory
statistical baselines for assessing the forecasting performance
of Time Series Foundation Models. They also provide a reference
for evaluating whether models incorporating future information
outperform conventional forecasting methods.

Additionally, the Seasonal Naive method is used to validate
the MASE implementation through a sanity check.

### 9.1 Pretraining Data

Not applicable. None of these statistical baselines relies on
pretrained weights or external training datasets. When parameter
estimation is required, it is performed using only the historical
observations available at each forecast origin.

## 10. References
