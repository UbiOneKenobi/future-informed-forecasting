# Statistical Baselines

## 1. Model Overview

### 1.1 Seasonal Naive

The Seasonal Naive method is a simple statistical forecasting technique that predicts future values using the most recent historical observation from the corresponding seasonal position. It is particularly suitable for time series with stable seasonal patterns
	(Nixtla, n.d.-c).

### 1.2 AutoETS

AutoETS is a statistical forecasting algorithm that automatically selects the most appropriate ETS model for a given time series by estimating the parameters of candidate models through maximum likelihood estimation (MLE) and comparing them using an information criterion, typically the AICc (Nixtla, n.d.-b).

### 1.3 AutoARIMA

AutoARIMA is a statistical forecasting algorithm that automatically selects the most appropriate ARIMA model for a given time series in a similar way as AutoETS, by first computing the number of differences using repeated KPSS tests, then estimating the parameters of candidate models through maximum likelihood estimation (MLE) and comparing them using an information criterion, typically the AICc (Nixtla, n.d.-a).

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

### 2.2 AutoETS and AutoARIMA

Unlike individual ETS and ARIMA models, AutoETS and AutoARIMA do not rely on a single forecasting equation. Instead, they estimate the parameters of candidate ETS and ARIMA models and select the admissible model with the lowest corrected Akaike Information Criterion (AICc).

$$
\mathrm{AIC}=-2\log(L)+2k
$$

$$
\mathrm{AICc}=\mathrm{AIC}+
\frac{2k(k+1)}{T-k-1}
$$


where:

- $L$ is the maximized likelihood.
- $k$ is the number of estimated parameters, including the residual variance. The parameter count differs between ETS and ARIMA models.
- $T$ is the number of observations used for model estimation, accounting for differencing in ARIMA models.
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
| Component | Specification |
|---|---|
| Operating system | Windows |
| CPU | Intel Core i7-8550U @ 1.80 GHz |
| Physical cores | 4 |
| Logical processors | 8 |
| RAM | 16 GB |
| GPU | Not required |
| Python | 3.11.9 |
| StatsForecast | 2.0.1 |
| Package manager | uv |
| Dependency management | `pyproject.toml` and `uv.lock` |
## 6. Licensing 
### Common licensing information

- **Code license:** Apache License 2.0.
- **Commercial use:** Permitted, subject to license terms.
- **Weights license:** Not applicable.
- **Source:** [Official LICENSE](https://github.com/Nixtla/statsforecast/blob/main/LICENSE)
- **Accessed:** 2026-12-10.

## 7. CPU Benchmark

Computational performance was evaluated on 100 synthetic weekly time series generated using an additive data-generating process incorporating level, trend, seasonality, and Gaussian noise.

### Benchmark Configuration

| Parameter | Value |
|---|---|
| Number of time series | 100 |
| Context length | 200 observations |
| Frequency | Weekly |
| Seasonal period | 52 |
| Forecast horizon | 1 |
| Random seed | 42 |
| Prediction intervals | 80% and 95% |
| Parallel jobs | All available logical processors (`n_jobs=-1`) |
| Number of measured runs | 1 per model |
| Timing method | `time.perf_counter()` |

### Benchmark Results

| Model | Total execution time (s) | Average time per forecast (s) |
|---|---:|---:|
| Seasonal Naive | 13.07 | 0.1307 |
| AutoETS | 25.78 | 0.2578 |
| AutoARIMA | 795.12 | 7.9512 |

Execution times include model fitting, where applicable, point forecast generation, and prediction interval computation. Dataset generation and output validation are excluded from the measurement.

All three models successfully passed the forecast validation checks.

These results represent preliminary computational measurements on synthetic data. Execution times on the M5 dataset may differ depending on series characteristics, context length, model selection complexity, and hardware conditions.

## 8. Limitations and known issues 
### 8.1 Seasonal Naive
The Seasonal Naive method cannot extrapolate long-term trends or anticipate changes in seasonal patterns. It is also sensitive to calendar misalignment, particularly when annual seasonality is approximated using a 52-week period. Furthermore, it cannot incorporate known future covariates or textual information.

### 8.2 AutoETS

The main limitations of AutoETS are its inability to incorporate exogenous regressors, its limited ability to account for moving holidays, and the computational and statistical challenges associated with long seasonal periods.

### 8.3 AutoARIMA

The main limitations are its high computational cost in the presence of long seasonal periods and,  in its univariate configuration, the inability of incorporating known future covariates or any other information other than the time series.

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

Hyndman, R. J., & Khandakar, Y. (2008). Automatic time series forecasting: The forecast package for R. *Journal of Statistical Software, 27*(3). https://doi.org/10.18637/jss.v027.i03

Hyndman, R. J., Athanasopoulos, G., Garza, A., Challu, C., Mergenthaler, M., & Olivares, K. G. (2026). *Forecasting: Principles and practice, the Pythonic way*. OTexts. https://otexts.com/fpppy/ (Accessed December 14, 2026).

Nixtla. (n.d.-a). *AutoARIMA model*. StatsForecast documentation. Retrieved December 10, 2026, from https://nixtlaverse.nixtla.io/statsforecast/docs/models/autoarima.html

Nixtla. (n.d.-b). *AutoETS model*. StatsForecast documentation. Retrieved December 10, 2026, from https://nixtlaverse.nixtla.io/statsforecast/docs/models/autoets.html

Nixtla. (n.d.-c). *Seasonal Naive model*. StatsForecast documentation. Retrieved December 14, 2026, from https://nixtlaverse.nixtla.io/statsforecast/src/core/models.html

Nixtla. (n.d.-d). *StatsForecast* (Version 2.0.1) [Computer software]. GitHub. Retrieved December 10, 2026, from https://github.com/Nixtla/statsforecast

Nixtla. (n.d.-e). *StatsForecast: Apache License 2.0*. GitHub. Retrieved December 10, 2026, from https://github.com/Nixtla/statsforecast/blob/main/LICENSE