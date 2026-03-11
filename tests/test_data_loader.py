import pytest
import pandas as pd
from app.data_loader import load_csv

def test_load_csv_success():
    # Attempt to load the real dataset if it exists
    df = load_csv("heart.csv")
    if df is not None:
        assert isinstance(df, pd.DataFrame)
        assert "target" in df.columns
        assert not df.empty

def test_load_csv_file_not_found():
    df = load_csv("non_existent_file.csv")
    assert df is None

def test_load_csv_empty_file(tmp_path):
    empty_file = tmp_path / "empty.csv"
    empty_file.write_text("")
    
    df = load_csv(str(empty_file))
    assert df is None
