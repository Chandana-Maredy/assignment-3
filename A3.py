import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import time

current_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_dir, "..", "datasets", "Lab Session Data.xlsx")

df = pd.read_excel(file_path, sheet_name="IRCTC Stock Price")

price = df["Price"].values

print("Mean (NumPy):", np.mean(price))
print("Variance (NumPy):", np.var(price))

def my_mean(x):
    return sum(x) / len(x)

def my_variance(x):
    m = my_mean(x)
    return sum((i - m) ** 2 for i in x) / len(x)

print("Mean (User):", my_mean(price))
print("Variance (User):", my_variance(price))

numpy_time = []
user_time = []

for _ in range(10):
    start = time.time()
    np.mean(price)
    np.var(price)
    numpy_time.append(time.time() - start)

    start = time.time()
    my_mean(price)
    my_variance(price)
    user_time.append(time.time() - start)

print("Average NumPy Time:", np.mean(numpy_time))
print("Average User Function Time:", np.mean(user_time))

wed = df[df["Day"] == "Wed"]
print("Wednesday Mean:", wed["Price"].mean())

apr = df[df["Month"] == "Apr"]
print("April Mean:", apr["Price"].mean())

loss = df["Chg%"].apply(lambda x: x < 0)
print("Probability of Loss:", loss.mean())

wed_profit = wed["Chg%"].apply(lambda x: x > 0)
print("Probability of Profit on Wednesday:", wed_profit.mean())

print("Conditional Probability:", wed_profit.mean())

plt.scatter(df["Day"], df["Chg%"])
plt.xlabel("Day")
plt.ylabel("Change %")
plt.title("Change % vs Day")
plt.show()