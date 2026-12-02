import csv
from datetime import datetime

with open("data/sales.csv", "r") as file:
    print("Sales CSV opened successfully.")

print("\nExercise 2:")
with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)

print("\nExercise 3:")
with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)
    header = next(reader)

    print("Header:", header)

    for row in reader:
        print(row)