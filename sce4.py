import numpy as np

stock = np.array([
    [50, 60, 70],
    [65, 55, 80],
    [45, 75, 85]
])

# Maximum stock per branch (column-wise)
max_stock = np.max(stock, axis=0)

# Convert to single row
report = max_stock.reshape(1, -1)

print("Stock Matrix:\n", stock)
print("\nMaximum per Branch:\n", max_stock)
print("\nSingle Row Format:\n", report)