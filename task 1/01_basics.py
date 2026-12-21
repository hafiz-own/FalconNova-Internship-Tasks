import numpy as np

# Rows are days, columns are products.
sales = np.array([
    [12, 7, 10],
    [15, 9, 6],
    [8, 11, 14],
    [10, 6, 12],
])
days = np.arange(1, 5)
discounts = np.linspace(0, 0.20, 5)

print("Days:", days)
print("Discount rates:", discounts)
print("Empty day:", np.zeros(3, dtype=int))
print("Sample order:", np.ones(3, dtype=int))
print("Shape:", sales.shape)
print("Dimensions:", sales.ndim)
print("Data type:", sales.dtype)
print("Size:", sales.size)
