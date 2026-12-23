import pandas as pd

sales = pd.DataFrame({
    "product": ["Pen", "Notebook", "Pencil", "Pen"],
    "units": [12, 7, 10, 15],
    "price": [5, 8, 3, 5],
}, index=[101, 102, 103, 104])

print("First two orders by label:\n", sales.loc[101:102, ["product", "units"]])
print("First two orders by position:\n", sales.iloc[:2, :2])

budget_orders = (sales["units"] >= 10) & (sales["price"] <= 5)
print("Budget orders:\n", sales[budget_orders])
print("Pen orders with query:\n", sales.query("product == 'Pen'"))

print("Selected columns:\n", sales[["product", "price"]])
print("Without the price column:\n", sales.drop(columns="price"))
print("Without order 102:\n", sales.drop(index=102))
