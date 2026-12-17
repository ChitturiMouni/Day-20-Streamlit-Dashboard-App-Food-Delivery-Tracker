import argparse
from pathlib import Path
import numpy as np
import pandas as pd

def generate_data(rows=40000, seed=42):
    if rows < 1:
        raise ValueError("rows must be positive")
    rng = np.random.default_rng(seed)
    dates = pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, rows), unit="D")
    cities = rng.choice(["Hyderabad", "Vijayawada", "Visakhapatnam", "Guntur", "Rajahmundry"], rows)
    categories = rng.choice(["Biryani", "Pizza", "Burgers", "South Indian", "Desserts"], rows)
    quantity = rng.integers(1, 5, rows)
    price = np.round(rng.uniform(90, 650, rows), 2)
    discount = np.round(rng.choice([0, 0, 10, 20, 30, 50], rows), 2)
    fee = np.round(rng.uniform(10, 45, rows), 2)
    sales = np.round(quantity * price - discount + fee, 2)
    return pd.DataFrame({
        "order_id":[f"O{i:07d}" for i in range(1, rows+1)],
        "order_date":dates.strftime("%Y-%m-%d"),
        "customer_id":[f"C{int(x):06d}" for x in rng.integers(1, max(2, rows//2), rows)],
        "city":cities, "category":categories, "quantity":quantity,
        "unit_price":price, "discount":discount, "sales":sales,
        "delivery_fee":fee, "payment_method":rng.choice(["UPI","Card","Cash","Wallet"], rows)
    })

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--rows",type=int,default=40000)
    p.add_argument("--output",default="data/food_delivery_sales.csv")
    a=p.parse_args()
    path=Path(a.output); path.parent.mkdir(parents=True,exist_ok=True)
    generate_data(a.rows).to_csv(path,index=False)
    print(f"Generated {a.rows:,} orders: {path}")
if __name__=="__main__": main()
