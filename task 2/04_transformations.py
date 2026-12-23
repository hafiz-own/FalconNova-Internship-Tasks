import pandas as pd

sales = pd.DataFrame({
    "product": [" pen ", "NOTEBOOK", " pencil"],
    "region": ["N", "S", "N"],
    "status": ["paid", "awaiting payment", "paid"],
    "units": [12, 7, 10],
    "price": [5, 8, 3],
})

sales["product"] = sales["product"].str.strip().str.title()
sales["region"] = sales["region"].map({"N": "North", "S": "South"})
sales["status"] = sales["status"].replace({"awaiting payment": "pending"})
sales["order_size"] = sales["units"].apply(lambda units: "bulk" if units >= 10 else "standard")
sales["revenue"] = sales["units"] * sales["price"]

print("Prepared sales:\n", sales)
