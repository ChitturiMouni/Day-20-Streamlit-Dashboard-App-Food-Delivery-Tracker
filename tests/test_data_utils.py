import pandas as pd
import pytest
from src.generate_data import generate_data
from src.data_utils import validate_sales_data

def test_generator_row_count():
    assert len(generate_data(40000)) == 40000

def test_valid_data():
    assert len(validate_sales_data(generate_data(25))) == 25

def test_empty_input():
    with pytest.raises(ValueError,match="empty"):
        validate_sales_data(pd.DataFrame())

def test_missing_column():
    df=generate_data(10).drop(columns=["city"])
    with pytest.raises(ValueError,match="Missing required columns"):
        validate_sales_data(df)

def test_duplicate_order_id():
    df=generate_data(10); df.loc[1,"order_id"]=df.loc[0,"order_id"]
    with pytest.raises(ValueError,match="unique"):
        validate_sales_data(df)

def test_invalid_date():
    df=generate_data(10); df.loc[0,"order_date"]="not-a-date"
    with pytest.raises(ValueError,match="invalid"):
        validate_sales_data(df)

def test_negative_quantity():
    df=generate_data(10); df.loc[0,"quantity"]=-1
    with pytest.raises(ValueError,match="cannot be negative"):
        validate_sales_data(df)
