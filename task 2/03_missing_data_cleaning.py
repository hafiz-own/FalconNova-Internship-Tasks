import pandas as pd

sales = pd.DataFrame({
    "Product": ["Pen", "Notebook", None, "Pen"],
    "Units Sold": ["12", "7", "10", "12"],
    "Discount": [0.10, None, 0.05, 0.10],
    "Order Date": ["2026-01-05", "2026-01-06", "2026-01-07", "2026-01-05"],
})

print("Missing values:\n", sales.isna())
print("Missing count per column:\n", sales.isnull().sum())
print("Duplicate rows:\n", sales[sales.duplicated()])

clean = sales.dropna(subset=["Product"]).drop_duplicates(ignore_index=True)
clean = clean.rename(columns={
    "Product": "product",
    "Units Sold": "units",
    "Discount": "discount",
    "Order Date": "order_date",
})
clean["discount"] = clean["discount"].fillna(0)
clean["units"] = clean["units"].astype(int)
clean["order_date"] = pd.to_datetime(clean["order_date"], format="%Y-%m-%d")

print("Cleaned sales:\n", clean)
print("Data types:\n", clean.dtypes)
