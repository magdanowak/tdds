import pandas as pd
import pytest

from titanic.data_preprocessing import fill_missing_age

@pytest.fixture
def df():
    return pd.DataFrame({"Age": [20.0, None, 30.0, 37.0]})


def test_returns_dataframe(df):
    result = fill_missing_age(df)
    assert isinstance(result, pd.DataFrame)

def test_missing_values_filled(df):
    result = fill_missing_age(df)
    assert result["Age"].isna().sum() == 0

def test_missing_value_filled_with_median(df):
    result = fill_missing_age(df)
    assert result['Age'].iloc[1] == 30.0

def test_does_not_modify_original(df):
    original_df = df.copy()
    _ = fill_missing_age(df)
    pd.testing.assert_frame_equal(df, original_df)

def test_median_strategy(df):
    result = fill_missing_age(df, strategy="median")
    assert result['Age'].iloc[1] == 30.0

def test_mean_strategy(df):
    result = fill_missing_age(df, strategy="mean")
    assert result["Age"].iloc[1] == 29.0

def test_raises_when_strategy_unknown(df):
    with pytest.raises(ValueError, match="Unknown strategy"):
        fill_missing_age(df, strategy="mode")

def test_raises_when_all_values_null():
    df = pd.DataFrame({"Age": [None, None]})
    with pytest.raises(ValueError, match="All values are null"):
        print(fill_missing_age(df))
