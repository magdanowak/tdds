---
marp: true
class: top
paginate: true

style: |
 section {
   align-content: start;
 }

---

# The Feature: a function filling missing age

<style scoped> table { font-size: 20px; }</style>
|    |   PassengerId |   Survived |   Pclass | Sex    |   Age |   SibSp |   Parch | Ticket           |    Fare | Cabin   | Embarked   |
|---:|--------------:|-----------:|---------:|:-------|------:|--------:|--------:|:-----------------|--------:|:--------|:-----------|
|  0 |             1 |          0 |        3 | male   |    22 |       1 |       0 | A/5 21171        |  7.25   | nan     | S          |
|  1 |             2 |          1 |        1 | female |    38 |       1 |       0 | PC 17599         | 71.2833 | C85     | C          |
|  2 |             3 |          1 |        3 | female |    26 |       0 |       0 | STON/O2. 3101282 |  7.925  | nan     | S          |
|  3 |             4 |          1 |        1 | female |    35 |       1 |       0 | 113803           | 53.1    | C123    | S          |
|  4 |             5 |          0 |        3 | male   |    35 |       0 |       0 | 373450           |  8.05   | nan     | S          |


---
# The function exists and returns a DataFrame

```python
import pandas as pd
from data_preprocessing import fill_missing_age

def test_returns_dataframe():
    df = pd.DataFrame({"Age": [20.0, None, 30.0]})
    result = fill_missing_age(df)
    assert isinstance(result, pd.DataFrame)
```

<div data-marpit-fragment>

```python
import pandas as pd

def fill_missing_age(df: pd.DataFrame) -> pd.DataFrame:
    return df
```

</div>

---
# The result has no missing values in 'Age' column

```python
def test_missing_values_filled():
    df = pd.DataFrame({"Age": [20.0, None, 30.0]})
    result = fill_missing_age(df)
    assert result['Age'].isna().sum() == 0
```

<div data-marpit-fragment>

```python
def fill_missing_age(df: pd.DataFrame) -> pd.DataFrame:
    df['Age'] = df['Age'].fillna(0)
    return df 
```

</div>

---

# Missing values are filled with the median

```python
def test_missing_value_filled_with_median():
    df = pd.DataFrame({"Age": [20.0, None, 30.0]})
    result = fill_missing_age(df)
    assert result['Age'].iloc[1] == 25.0
```

<div data-marpit-fragment>

```python
def fill_missing_age(df: pd.DataFrame) -> pd.DataFrame:
    median = df['Age'].median()
    df['Age'] = df['Age'].fillna(median)
    return df 
```

</div>

---
# The original DataFrame isn't modified

```python
def test_does_not_modify_original():
    df = pd.DataFrame({"Age": [20.0, None, 30.0]})
    original_df = df.copy()
    _ = fill_missing_age(df)
    assert pd.testing.assert_frame_equal(df, original_df)
```

<div data-marpit-fragment>

```python
def fill_missing_age(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    median = df['Age'].median()
    df['Age'] = df['Age'].fillna(median)
    return df
```

</div>

---

# Median is a selectable strategy
```python
def test_median_strategy():
    df = pd.DataFrame({"Age": [20.0, None, 30.0]})
    result = fill_missing_age(df, strategy="median")
    assert result['Age'].iloc[1] == 25.0
```

<div data-marpit-fragment>

```python
def fill_missing_age(df: pd.DataFrame, strategy: str = "median") -> pd.DataFrame:
    df = df.copy()
    median = df['Age'].median()
    df['Age'] = df['Age'].fillna(median)
    return df
```

</div>

---

# Support mean strategy

```python
def test_mean_strategy():
    df = pd.DataFrame({"Age": [20.0, None, 30.0, 37.0]})
    result = fill_missing_age(df, strategy="mean")
    assert result['Age'].iloc[1] == 29.0
```

<div data-marpit-fragment>

```python
def fill_missing_age(df: pd.DataFrame, strategy: str = "median") -> pd.DataFrame:
    df = df.copy()
    if strategy == "median":
        fill_value = df['Age'].median()
    elif strategy == "mean":
        fill_value = df['Age'].mean()
    df['Age'] = df['Age'].fillna(fill_value)
    return df
```

</div>

---

# Raise an error if strategy is unknown

```python
def test_raises_when_strategy_unknown():
    df = pd.DataFrame({"Age": [20.0, None, 30.0, 37.0]})
    with pytest.raises(ValueError, match="Unknown strategy"):
        fill_missing_age(df, strategy="mode")
```

<div data-marpit-fragment>

```python
def fill_missing_age(df: pd.DataFrame, strategy: str = "median") -> pd.DataFrame:
    df = df.copy()
    if strategy == "median":
        fill_value = df['Age'].median()
    elif strategy == "mean":
        fill_value = df['Age'].mean()
    else:
        raise ValueError("Unknown strategy")
    df['Age'] = df['Age'].fillna(fill_value)
    return df
```

</div>

---

# Raise an error if all values are null

```python
def test_raises_when_all_values_null():
    df = pd.DataFrame({"Age": [None, None]})
    with pytest.raises(ValueError, match="All values are null"):
        print(fill_missing_age(df))
```

<div data-marpit-fragment>

```python
def fill_missing_age(df: pd.DataFrame, strategy: str = "median") -> pd.DataFrame:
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
```

</div>

---

```python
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
        fill_missing_age(df)

```

---

```
> pytest                                      
==================================== test session starts ====================================
platform win32 -- Python 3.12.6, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\magda\PycharmProjects\TestDrivenDS
collected 8 items                                                                            

tests\test_data_preprocessing.py ........                                              [100%]

===================================== 8 passed in 0.72s =====================================
```