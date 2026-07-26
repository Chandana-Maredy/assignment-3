import pandas as pd
from scipy.spatial.distance import minkowski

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

p = int(input("Enter value of p: "))

my_distance = minkowski_distance(vector1, vector2, p)
scipy_distance = minkowski(vector1, vector2, p)

print("Distance using Own Function :", my_distance)
print("Distance using scipy :", scipy_distance)

if abs(my_distance - scipy_distance) < 1e-6:
    print("Both results are equal.")
else:
    print("Results are different.")