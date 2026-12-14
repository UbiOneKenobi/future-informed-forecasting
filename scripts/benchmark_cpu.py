import numpy as np
import pandas as pd


def generate_synthetic_series(
    n_series: int = 100,
    context_length: int = 200,
    season_length: int = 52,
    seed: int = 42,
) -> pd.DataFrame:

    # Initialize the random number generator
    rng = np.random.default_rng(seed)

    # Create the time index and weekly dates
    t = np.arange(context_length)

    dates = pd.date_range(
        start="2020-01-05",
        periods=context_length,
        freq="W-SUN",
    )

    # Initialize the list of DataFrames
    frames = []

    for i in range(n_series):

        # Generate series identifier
        series_id = f"series_{i:03d}"

        # Randomly generate DGP parameters
        level = rng.uniform(100, 500)
        beta = rng.uniform(-0.2, 0.5)
        amplitude = rng.uniform(10, 30)
        phase = rng.uniform(0, 2 * np.pi)

        # Generate time series components
        trend = beta * t

        seasonality = amplitude * np.sin(
            2 * np.pi * t / season_length + phase
        )

        noise = rng.normal(
            loc=0,
            scale=5,
            size=context_length,
        )

        # Generate the target time series
        y = level + trend + seasonality + noise

        # Create a DataFrame for the individual series
        df = pd.DataFrame({
            "unique_id": series_id,
            "ds": dates,
            "y": y,
        })

        # Store the individual DataFrame
        frames.append(df)

    # Combine all series into a single DataFrame
    return pd.concat(frames, ignore_index=True)

time_series_df = generate_synthetic_series()

# DataFrame Sanity Check

# 