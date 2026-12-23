from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd

units = pd.Series([12, 7, 10, 15], name="units")
sales = pd.DataFrame({
    "product": ["Pen", "Notebook", "Pencil", "Pen"],
    "units": units,
    "price": [5, 8, 3, 5],
})

print("Units:\n", units)
print("First two rows:\n", sales.head(2))
print("Last two rows:\n", sales.tail(2))
sales.info()
print("Summary:\n", sales.describe())
print("Shape:", sales.shape)
print("Columns:", sales.columns.tolist())
print("Data types:\n", sales.dtypes)

with TemporaryDirectory() as folder:
    csv_path = Path(folder) / "sales.csv"
    excel_path = Path(folder) / "sales.xlsx"
    json_path = Path(folder) / "sales.json"

    sales.to_csv(csv_path, index=False)
    sales.to_excel(excel_path, index=False, engine="openpyxl")
    sales.to_json(json_path, orient="records")

    print("CSV:\n", pd.read_csv(csv_path))
    print("Excel:\n", pd.read_excel(excel_path, engine="openpyxl"))
    print("JSON:\n", pd.read_json(json_path, orient="records"))
