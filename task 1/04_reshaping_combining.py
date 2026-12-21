import numpy as np

# Rows are days, columns are products.
sales = np.array([
    [12, 7, 10],
    [15, 9, 6],
    [8, 11, 14],
    [10, 6, 12],
])

print("Two batches:\n", sales.reshape(2, 6))
print("Flat copy:", sales.flatten())
print("Flat view:", sales.ravel())
print("Products by day:\n", sales.T)

first, last = np.split(sales, 2)
print("Reversed halves:\n", np.concatenate((last, first)))
print("Extra day:\n", np.vstack((sales, [9, 4, 8])))
daily_units = sales.sum(axis=1, keepdims=True)
print("With daily totals:\n", np.hstack((sales, daily_units)))
