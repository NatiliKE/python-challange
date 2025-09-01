# Import libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import requests

# -----------------------------
# 1. NumPy: Array & Mean
# -----------------------------
arr = np.arange(1, 11)  # Numbers from 1 to 10
mean_val = np.mean(arr)
print("NumPy Array:", arr)
print("Mean of Array:", mean_val)

# -----------------------------
# 2. Pandas: Small DataFrame
# -----------------------------
data = {
    "Name": ["Alice", "Bob", "Charlie", "Diana"],
    "Age": [24, 30, 22, 28],
    "Score": [85, 90, 95, 88]
}
df = pd.DataFrame(data)
print("\nPandas DataFrame:")
print(df)
print("\nSummary Statistics:")
print(df.describe())

# -----------------------------
# 3. Requests: Fetch Data from API
# Example: Fetching a random joke from an API
# -----------------------------
url = "https://official-joke-api.appspot.com/random_joke"
response = requests.get(url)
if response.status_code == 200:
    joke = response.json()
    print("\nHere's a random joke:")
    print(f"{joke['setup']} - {joke['punchline']}")
else:
    print("Failed to fetch data from API")

# -----------------------------
# 4. Matplotlib: Simple Line Graph
# -----------------------------
y = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]  # Squares of 1-10
x = np.arange(1, 11)

plt.plot(x, y, marker='o', linestyle='-', color='b')
plt.title("Line Graph: Squares of Numbers 1-10")
plt.xlabel("Number")
plt.ylabel("Square")
plt.grid(True)
plt.show()
