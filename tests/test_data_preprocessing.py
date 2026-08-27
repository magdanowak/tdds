import pytest
import numpy as np
import pandas as pd

from titanic.data_preprocessing import fill_missing_age


@pytest.fixture
def sample_df():
    return pd.DataFrame(
        {
            "age": [22.0, np.nan, 30.0, np.nan, 40.0],
            "fare": [7.25, 71.28, 7.92, 8.05, 53.10],
        }
    )


def test_no_nulls_after_fill(sample_df):
    result = fill_missing_age(sample_df)
    assert result["age"].isna().sum() == 0


def test_median_values_correct(sample_df):
    result = fill_missing_age(sample_df, strategy="median")
    median = sample_df["age"].median()  # 30.0
    assert result.loc[1, "age"] == median
    assert result.loc[3, "age"] == median


def test_mean_values_correct(sample_df):
    result = fill_missing_age(sample_df, strategy="mean")
    mean = sample_df["age"].mean()  # ~30.67
    assert np.isclose(result.loc[1, "age"], mean)
    assert np.isclose(result.loc[3, "age"], mean)


def test_non_null_values_unchanged(sample_df):
    result = fill_missing_age(sample_df)
    assert result.loc[0, "age"] == 22.0
    assert result.loc[2, "age"] == 30.0
    assert result.loc[4, "age"] == 40.0


def test_original_not_modified(sample_df):
    original_null_count = sample_df["age"].isna().sum()
    fill_missing_age(sample_df)
    assert sample_df["age"].isna().sum() == original_null_count


def test_invalid_strategy_raises_error(sample_df):
    with pytest.raises(ValueError, match="Unknown strategy"):
        fill_missing_age(sample_df, strategy="magic")


def test_other_columns_unchanged(sample_df):
    result = fill_missing_age(sample_df)
    assert list(result["fare"]) == list(sample_df["fare"])


def test_row_count_unchanged(sample_df):
    result = fill_missing_age(sample_df)
    assert len(result) == len(sample_df)


def test_no_nans_input_returns_same_values():
    df = pd.DataFrame({"age": [20.0, 30.0, 40.0]})
    result = fill_missing_age(df)
    assert list(result["age"]) == [20.0, 30.0, 40.0]


def test_all_nans_fills_with_nan():
    df = pd.DataFrame({"age": [np.nan, np.nan, np.nan]})
    result = fill_missing_age(df)
    # median of all NaN is NaN, so they stay NaN
    assert result["age"].isna().sum() == 3
