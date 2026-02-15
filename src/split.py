def time_series_split(df, split_ratio=0.7):
    split_index = int(len(df) * split_ratio)

    train = df.iloc[:split_index]
    test = df.iloc[split_index:]

    return train, test