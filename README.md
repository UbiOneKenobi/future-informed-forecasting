# Future-Informed Forecasting

Benchmarking zero-shot time series forecasting models with known future covariates and textual information on real-world datasets.

## Research question

Do zero-shot time series forecasting models improve their predictive performance when provided with information known in advance about the future, in the form of structured covariates or textual information?

Which models benefit the most from this information?

## Research objectives

1. Survey and document available time series foundation models, including their input capabilities, computational requirements, dependencies, and licensing conditions.
2. Evaluate the predictive value of known future covariates on real-world retail sales data.
3. Investigate the predictive value of textual information and compare it with equivalent structured covariates.

## Datasets

| Dataset | Domain | Role |
|---|---|---|
| M5 | Retail sales | Primary experimental dataset |
| Time-MMD | Multimodal time series | Secondary dataset for textual information |

Datasets are not distributed with this repository. Data acquisition and preprocessing scripts will be provided.

## Models

The planned benchmark includes:

- Seasonal Naive
- AutoETS
- AutoARIMA
- AutoARIMA with exogenous regressors
- Chronos-2
- Timestral (28M and 209M)
- MIGAS-1.5
- Chronos-2 with covariates extracted from text
- TimesFM 2.5 and 3.0 (conditional on CPU feasibility)

## Experimental design

The evaluation follows a rolling-origin forecasting protocol. On M5, the forecasting horizon is eight weeks, with eight forecast origins per series.

For models that support additional information, four experimental conditions are considered:

| Condition | Description |
|---|---|
| None | Historical target series only |
| True | Correct additional information |
| Neutral | Additional input without useful predictive information |
| Swapped | Additional information from another period of the same series |

The primary comparison is between the true and neutral conditions, allowing the informational value of the additional input to be distinguished from the effect of its mere presence.

Only information available at the forecast origin is permitted.

## Evaluation

Planned evaluation metrics include:

- Weighted Absolute Percentage Error (WAPE)
- Mean Absolute Scaled Error (MASE)
- Forecast bias
- Quantile loss
- 80% prediction interval coverage

For M5, uncertainty will be assessed using series-level bootstrap confidence intervals.

All evaluation metrics will be derived from a standardized long-format results table.

## Planned repository structure

| Directory | Purpose |
|---|---|
| `configs/` | Experimental configurations |
| `data/` | Local datasets, excluded from version control |
| `src/` | Reusable Python source code |
| `scripts/` | Command-line execution scripts |
| `tests/` | Automated tests and sanity checks |
| `notebooks/` | Analysis and visualization |
| `docs/` | Model and dataset documentation |
| `results/` | Experimental results |

## Installation

Requirements:

- Python 3.11 or later
- uv
- Git

Clone the repository:

```bash
git clone https://github.com/UbiOneKenobi/future-informed-forecasting.git
cd future-informed-forecasting
```

Install the main project environment:

```bash
uv sync --locked
```

Verify the core dependencies:

```bash
uv run --locked python -c "import numpy, pandas, duckdb, pyarrow; print('OK')"
```

Model-specific environments and execution instructions will be documented as development progresses.

## Reproducibility

The project is designed around the following principles:

- Fixed random seeds
- Version-controlled experimental configurations
- Locked software dependencies
- Pinned model weight revisions
- Standardized forecasting interfaces
- Consistent evaluation across models
- Prevention of data leakage and look-ahead bias
- CPU-based execution

## Project status

Under active development. The initial repository structure and main Python environment have been configured. Experimental implementations and results are not yet available.

## Author and supervision

**Author:** Umberto Tosi Zanetti  
**Institution:** Bocconi University  
**Research supervisor:** Daniele Tonini

## License

This repository is released under the MIT License. Third-party models and datasets remain subject to their respective licensing conditions.