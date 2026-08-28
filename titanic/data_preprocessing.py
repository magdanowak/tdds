import pandas as pd


def load_titanic_data(path):
    """Load Titanic dataset"""
    return pd.read_csv(path)


def fill_missing_age(df: pd.DataFrame, strategy: str = "median") -> pd.DataFrame:
    """Fill missing Age values with a given strategy."""
    if df['Age'].isnull().all():
        raise ValueError("All values are null")
    df = df.copy()
    if strategy == "median":
        fill_value = df['Age'].median()
    elif strategy == "mean":
        fill_value = df['Age'].mean()
    else:
        raise ValueError("Unknown strategy")
    df['Age'] = df['Age'].fillna(fill_value)
    return df


def drop_columns(df, columns):
    """Drop specified columns from dataframe."""
    missing = [col for col in columns if col not in df.columns]
    if missing:
        raise KeyError(f"Columns not found in dataframe: {missing}")
    return df.drop(columns=columns)


def encode_categorical(df, column):
    """One-hot encode a categorical column."""
    if column not in df.columns:
        raise KeyError(f"Column '{column}' not found in dataframe")
    dummies = pd.get_dummies(df[column], prefix=column, drop_first=True)
    df = pd.concat([df.drop(columns=[column]), dummies], axis=1)
    return df


def remove_outliers_iqr(df, column, multiplier=1.5):
    """Remove outliers using IQR method."""
    if column not in df.columns:
        raise KeyError(f"Column '{column}' not found")
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - multiplier * IQR
    upper = Q3 + multiplier * IQR
    return df[(df[column] >= lower) & (df[column] <= upper)]
