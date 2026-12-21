import numpy as np

# Rows are days, columns are products.
sales = np.array([
    [12, 7, 10],
    [15, 9, 6],
    [8, 11, 14],
    [10, 6, 12],
])
prices = np.array([5, 8, 3])

revenue = sales * prices
print("Revenue by product and day:\n", revenue)
print("First two days combined:", sales[0] + sales[1])
print("Change since yesterday:", sales[-1] - sales[-2])
print("Share of units sold:", np.round(sales.sum(axis=0) / sales.sum(), 3))
print("Distance from 10 units:\n", np.abs(sales - 10))
print("Total units:", sales.sum())
print("Average per product:", sales.mean(axis=0))
print("Min and max:", sales.min(), sales.max())
print("Standard deviation:", sales.std().round(2))
