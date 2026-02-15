import pandas as pd


def load_data(path):
    """Load dataset and ensure proper timestamp handling."""
    df = pd.read_csv(path)

    # convert to datetime
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    # sort by time (VERY IMPORTANT)
    df = df.sort_values("timestamp")

    return df


def create_lag_features(df, column="price"):
    """Create lag features using past values."""
    df[f"{column}_lag_1"] = df[column].shift(1)
    df[f"{column}_lag_2"] = df[column].shift(2)
    return df


def create_rolling_features(df, column="price"):
    """Create rolling mean features."""
    df[f"{column}_rolling_mean_3"] = df[column].rolling(window=3).mean()
    return df


if __name__ == "__main__":
    df = load_data("data/sample_data.csv")
    df = create_lag_features(df)
    df = create_rolling_features(df)

    print(df.head())