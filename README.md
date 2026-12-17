# Day 20 – Food Delivery Tracker: Streamlit Sales Dashboard

Interactive dashboard for historical food-delivery sales analysis. It supports 40,000+ rows, validates uploaded CSV data, displays KPIs and interactive Plotly charts, and records processing time.

## One-command run
After installing dependencies and preparing data:
```bash
streamlit run app.py
```

## Setup (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m src.generate_data --rows 40000
streamlit run app.py
```

## Setup (macOS/Linux)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.generate_data --rows 40000
streamlit run app.py
```

## Dataset columns
`order_id`, `order_date`, `customer_id`, `city`, `category`, `quantity`, `unit_price`, `discount`, `sales`, `delivery_fee`, `payment_method`.
The sample generator creates synthetic data. Upload a CSV with these required columns to analyze another dataset.

## Dashboard features
- KPI cards: total sales, orders, average order value, and units sold.
- Date, city, and category filters.
- Interactive daily sales trend, category sales, city sales, and payment-method charts.
- Filtered data preview and CSV export.
- Processing time and record count display.

## 40,000-record performance
Generate 40,000 records using the command above. The app measures load/validation/aggregation time and displays the measured duration. Actual runtime depends on your computer; no fixed benchmark is assumed.

## Tests
```bash
pytest -q
```
GitHub Actions runs tests on every push and pull request. Run tests locally before pushing.

## Configuration
Settings are stored in `config.json` (date format, required columns, default data path, and warning threshold). Do not place secrets in config.

## Design notes
1. Validate required columns and parse dates/numeric fields.
2. Reject empty datasets, missing required values, negative quantities/prices/sales, and invalid date values.
3. Derive sales only when missing: quantity × unit_price − discount + delivery_fee.
4. Use Pandas groupby aggregations for chart summaries.
5. Apply filters before chart aggregation and export.

## Trade-offs
- Aggregating before plotting keeps charts responsive for 40,000 rows, but charts show summaries rather than every transaction.
- Synthetic data validates functionality but does not represent real business performance.
- CSV is easy to use but less efficient than columnar formats for very large datasets.
- Date and category filters improve exploration but can hide broader trends if left restrictive.

## Security and privacy
Use authorized, anonymized data. Do not upload customer names, phone numbers, exact addresses, payment-card data, passwords, or secrets. `.gitignore` excludes local datasets, reports, environments, and Streamlit secrets. Review data before sharing exports.

## Project structure
`app.py`, `config.json`, `requirements.txt`, `src/`, `tests/`, `data/`, `reports/`, `.github/workflows/tests.yml`, `README.md`, `DOCUMENTATION.md`.
