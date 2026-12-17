import json, time
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
from src.data_utils import validate_sales_data

st.set_page_config(page_title="Food Delivery Sales Dashboard",layout="wide")
st.title("Food Delivery Tracker – Historical Sales Dashboard")
st.caption("Explore order trends, sales performance, categories, cities, and payment methods.")

cfg=json.loads(Path("config.json").read_text(encoding="utf-8"))
uploaded=st.file_uploader("Upload food delivery sales CSV",type=["csv"])
start=time.perf_counter()
try:
    if uploaded:
        raw=pd.read_csv(uploaded)
        source="Uploaded CSV"
    elif Path(cfg["default_data_path"]).exists():
        raw=pd.read_csv(cfg["default_data_path"])
        source=cfg["default_data_path"]
    else:
        st.info("No dataset found. Generate sample data using the README command.")
        st.stop()
    df=validate_sales_data(raw)
    load_seconds=time.perf_counter()-start
except Exception as exc:
    st.error(f"Could not load dataset: {exc}")
    st.stop()

st.success(f"Loaded {len(df):,} records from {source} in {load_seconds:.3f} seconds.")
if len(df)>=cfg["large_dataset_warning_rows"]:
    st.info("40,000-record scale reached. Charts use grouped summaries for responsiveness.")

st.sidebar.header("Filters")
min_date,max_date=df.order_date.min().date(),df.order_date.max().date()
dates=st.sidebar.date_input("Order date range",value=(min_date,max_date),min_value=min_date,max_value=max_date)
cities=st.sidebar.multiselect("City",sorted(df.city.unique()),default=sorted(df.city.unique()))
cats=st.sidebar.multiselect("Category",sorted(df.category.unique()),default=sorted(df.category.unique()))
filtered=df.copy()
if isinstance(dates,(tuple,list)) and len(dates)==2:
    filtered=filtered[filtered.order_date.dt.date.between(dates[0],dates[1])]
if cities: filtered=filtered[filtered.city.isin(cities)]
if cats: filtered=filtered[filtered.category.isin(cats)]
elif not cats: filtered=filtered.iloc[0:0]

if filtered.empty:
    st.warning("No orders match the selected filters.")
    st.stop()

total_sales=filtered.sales.sum()
orders=len(filtered)
aov=total_sales/orders
units=filtered.quantity.sum()
c1,c2,c3,c4=st.columns(4)
c1.metric("Total Sales",f"₹{total_sales:,.2f}")
c2.metric("Total Orders",f"{orders:,}")
c3.metric("Average Order Value",f"₹{aov:,.2f}")
c4.metric("Units Sold",f"{units:,}")

left,right=st.columns(2)
daily=filtered.groupby(filtered.order_date.dt.date)["sales"].sum().rename_axis("order_date").reset_index()
left.subheader("Historical Daily Sales")
left.plotly_chart(px.line(daily,x="order_date",y="sales",markers=True,title="Sales over time"),use_container_width=True)
cat=filtered.groupby("category",as_index=False).sales.sum().sort_values("sales",ascending=False)
right.subheader("Sales by Category")
right.plotly_chart(px.bar(cat,x="category",y="sales",title="Category performance"),use_container_width=True)
left2,right2=st.columns(2)
city=filtered.groupby("city",as_index=False).sales.sum().sort_values("sales",ascending=False)
left2.subheader("Sales by City")
left2.plotly_chart(px.bar(city,x="city",y="sales",title="City performance"),use_container_width=True)
pay=filtered.groupby("payment_method",as_index=False).size()
right2.subheader("Orders by Payment Method")
right2.plotly_chart(px.pie(pay,names="payment_method",values="size",title="Payment mix"),use_container_width=True)

st.subheader("Filtered Orders")
st.dataframe(filtered, use_container_width=True)
st.download_button("Download filtered data as CSV",filtered.to_csv(index=False).encode("utf-8"),"food_delivery_filtered_sales.csv","text/csv")
st.caption(f"Rows displayed: {len(filtered):,} | Load and validation time: {load_seconds:.3f} seconds")
