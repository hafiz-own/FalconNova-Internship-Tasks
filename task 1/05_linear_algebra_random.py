import numpy as np

# Rows are days, columns are products.
sales = np.array([
    [12, 7, 10],
    [15, 9, 6],
    [8, 11, 14],
    [10, 6, 12],
])
prices = np.array([5, 8, 3])

print("Day 1 revenue:", np.dot(sales[0], prices))
print("Daily revenue:", sales @ prices)

rng = np.random.default_rng(42)
print("Random order:", rng.integers(1, 10, size=3))
print("Simulated demand:", rng.normal(loc=10, scale=2, size=5).round(1))
