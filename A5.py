import pandas as pd
import matplotlib.pyplot as plt

def minkowski_distance(vector1, vector2, p):
    distance = 0

    for a, b in zip(vector1, vector2):
        distance += abs(a - b) ** p

    return distance ** (1 / p)


file_path = "datasets/Lab Session Data.xlsx"

df = pd.read_excel(file_path, sheet_name="marketing_campaign")

df = df.select_dtypes(include=["number"])

vector1 = df.iloc[0]
vector2 = df.iloc[1]

p_values = []
distances = []

for p in range(1, 11):
    p_values.append(p)
    distances.append(minkowski_distance(vector1, vector2, p))

print("p\tDistance")
for p, d in zip(p_values, distances):
    print(f"{p}\t{d}")

plt.plot(p_values, distances, marker='o')
plt.xlabel("Value of p")
plt.ylabel("Minkowski Distance")
plt.title("Minkowski Distance for p = 1 to 10")
plt.grid(True)
plt.show()