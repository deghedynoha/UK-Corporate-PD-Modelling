import os
import pandas as pd
import pytest

@pytest.fixture(scope="module")
def df():
    return pd.read_parquet(os.environ["CVL_REGISTER_PATH"])

def test_unique_companies(df):
    assert df["company_number"].is_unique

def test_total_records(df):
    assert len(df) == 2130

def test_dated_cvl(df):
    assert df["selected_cvl_date"].notna().sum() == 2129

def test_unresolved_cases(df):
    assert df["selected_cvl_date"].isna().sum() == 1

def test_primary_source(df):
    assert df["selected_cvl_date"].equals(df["ch_date"])
