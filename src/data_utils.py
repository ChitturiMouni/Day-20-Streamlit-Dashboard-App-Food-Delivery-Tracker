import pandas as pd

REQUIRED = ["order_id","order_date","customer_id","city","category","quantity","unit_price","discount","delivery_fee","payment_method"]

def validate_sales_data(df):
    if df.empty:
        raise ValueError("Dataset is empty.")
    missing=[c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    data=df.copy()
    if data["order_id"].isna().any() or data["order_id"].duplicated().any():
        raise ValueError("order_id must be present and unique.")
    for col in ["quantity","unit_price","discount","delivery_fee"]:
        data[col]=pd.to_numeric(data[col],errors="coerce")
        if data[col].isna().any():
            raise ValueError(f"{col} contains missing or non-numeric values.")
    data["order_date"]=pd.to_datetime(data["order_date"],errors="coerce")
    if data["order_date"].isna().any():
        raise ValueError("order_date contains invalid or missing dates.")
    for col in ["city","category","payment_method","customer_id"]:
        if data[col].isna().any():
            raise ValueError(f"{col} contains missing values.")
    if (data[["quantity","unit_price","discount","delivery_fee"]]<0).any().any():
        raise ValueError("Quantity, prices, discounts, and fees cannot be negative.")
    if "sales" in data.columns:
        data["sales"]=pd.to_numeric(data["sales"],errors="coerce")
        if data["sales"].isna().any() or (data["sales"]<0).any():
            raise ValueError("sales must contain valid non-negative numbers.")
    else:
        data["sales"]=data["quantity"]*data["unit_price"]-data["discount"]+data["delivery_fee"]
    return data
