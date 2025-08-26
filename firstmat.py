import matplotlib.pyplot as plt

# Data
x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 30, 50]

# Plot graph
plt.plot(x, y, marker='^', linestyle=':', color='r', label="Sales")

# Labels & Title
plt.xlabel("Days")
plt.ylabel("Revenue")
plt.title("Sales Trend")
plt.legend()

# Show graph
plt.show()
