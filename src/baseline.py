import pandas as pd

def naive_forecast(df, column="price"):
    """
    Predict next value using previous value.
    """
    df["prediction"] = df[column].shift(1)
    return df