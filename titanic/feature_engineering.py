import pandas as pd
import numpy as np


def create_family_size(df):
    """Create family_size feature from sibsp and parch."""
    df = df.copy()
    if "sibsp" not in df.columns or "parch" not in df.columns:
        raise KeyError("Columns 'sibsp' and 'parch' are required")
    df["family_size"] = df["sibsp"] + df["parch"] + 1
    return df


def create_is_alone(df):
    """Create is_alone feature. Requires family_size column."""
    df = df.copy()
    if "family_size" not in df.columns:
        df = create_family_size(df)
    df["is_alone"] = (df["family_size"] == 1).astype(int)
    return df


def bin_age(df, bins=None, labels=None):
    """Bin age into categories."""
    df = df.copy()
    if "age" not in df.columns:
        raise KeyError("Column 'age' is required")
    if bins is None:
        bins = [0, 12, 18, 35, 60, 100]
    if labels is None:
        labels = ["Child", "Teenager", "Young Adult", "Adult", "Senior"]
    df["age_group"] = pd.cut(df["age"], bins=bins, labels=labels)
    return df


def extract_title(df):
    """Extract title from Name column."""
    df = df.copy()
    # Titanic dataset from seaborn doesn't have 'Name' but let's handle both
    if "name" in df.columns:
        name_col = "name"
    elif "Name" in df.columns:
        name_col = "Name"
    else:
        raise KeyError("No 'name' or 'Name' column found")

    df["title"] = df[name_col].str.extract(r" ([A-Za-z]+)\.")
    return df
