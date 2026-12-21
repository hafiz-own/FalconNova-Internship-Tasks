import numpy as np

# Rows are days, columns are products.
sales = np.array([
    [12, 7, 10],
    [15, 9, 6],
    [8, 11, 14],
    [10, 6, 12],
])
prices = np.array([5, 8, 3])

print("First sale count:", sales[0, 0])
print("Last two prices:", prices[-2:])
print("First two days, last two products:\n", sales[:2, 1:])
print("Counts above 10:", sales[sales > 10])
print("Days 1 and 3:\n", sales[[0, 2]])
