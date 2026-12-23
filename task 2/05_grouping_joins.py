import pandas as pd

sales = pd.DataFrame({
    "product": ["Pen", "Notebook", "Pencil", "Pen", "Notebook"],
    "region": ["North", "South", "North", "South", "North"],
    "units": [12, 7, 10, 15, 9],
})
catalog = pd.DataFrame({
    "product": ["Pen", "Notebook", "Pencil"],
    "price": [5, 8, 3],
})

summary = sales.groupby("product")["units"].agg(total_units="sum", average_units="mean")
print("Units by product:\n", summary)
print("Orders per region:\n", sales["region"].value_counts())
print("Largest orders first:\n", sales.sort_values("units", ascending=False))

by_region = sales.pivot_table(
    index="region", columns="product", values="units", aggfunc="sum", fill_value=0,
)
print("Units by region and product:\n", by_region)

extra_sales = pd.DataFrame({"product": ["Pen"], "region": ["North"], "units": [8]})
print("Orders with prices:\n", sales.merge(catalog, on="product", how="left"))
print("Orders with an extra batch:\n", pd.concat([sales, extra_sales], ignore_index=True))

sales_by_product = sales.set_index("product")
prices_by_product = catalog.set_index("product")
print("Orders joined by product index:\n", sales_by_product.join(prices_by_product))
