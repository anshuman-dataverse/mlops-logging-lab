import pytest
import pandas as pd
from app.analyzer import analyze_numeric_columns

def test_analyze_numeric_columns_success():
    df = pd.DataFrame({
        "age": [50, 60, 40],
        "cholesterol": [200, 250, 180],
        "text_col": ["a", "b", "c"]
    })
    
    results = analyze_numeric_columns(df)
    
    assert results is not None
    assert "age" in results
    assert "cholesterol" in results
    assert "text_col" not in results
    
    assert results["age"]["mean"] == 50.0
    assert results["age"]["max"] == 60.0
    
    assert results["cholesterol"]["mean"] == 210.0
    assert results["cholesterol"]["max"] == 250.0

def test_analyze_numeric_columns_no_numeric():
    df = pd.DataFrame({
        "text_col1": ["a", "b", "c"],
        "text_col2": ["x", "y", "z"]
    })
    
    results = analyze_numeric_columns(df)
    
    assert results is None

def test_analyze_numeric_columns_empty_df():
    df = pd.DataFrame()
    
    results = analyze_numeric_columns(df)
    
    assert results is None
