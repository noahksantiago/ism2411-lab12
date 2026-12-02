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

print("\nExercise 4:")
total_revenue = 0
with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)

    for row in reader:
        product = row[0]
        price = float(row[1])
        quantity = int(row[2])

        total = price * quantity
        total_revenue += total

        print(f"{product}: {quantity} units × ${price:.2f} = ${total:.2f}")
print(f"Total revenue: ${total_revenue:.2f}")

print("\nExercise 5:")
original_count = 0
written_count = 0
with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)

    with open("data/cleaned.csv", "w", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(["Product", "Price", "Qty", "Total"])

        for row in reader:
            product = row[0]
            price = float(row[1])
            quantity = int(row[2])
            total = price * quantity

            original_count += 1

            if total > 100:
                writer.writerow([product, f"{price:.2f}", quantity, f"{total:.2f}"])
                written_count += 1

print(f"Rows written: {written_count} out of {original_count}")


print("\nExercise 6:")
dict_total = 0
with open("data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])

        total = price * quantity
        dict_total += total

        print(f"{product}: ${total:.2f}")

print(f"Total revenue: ${dict_total:.2f}")

print("\nExercise 7:")
summary = {}
with open("data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])
        total = price * quantity

        summary[product] = summary.get(product, 0) + total

for product in sorted(summary):
    print(f"{product}: ${summary[product]:.2f}")

print("\nExercise 8:")
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
with open("data/run_log.txt", "a") as file:
    file.write(f"{timestamp} - Total revenue: ${total_revenue:.2f}\n")
print("Revenue successfully added to run log.")

#1. Python makes the ETL process more efficient because it allows busienss to automate
#repetitive and perform rpetitve tasks and large amounts of data without having
#to manually put in data. Excel is better for visuallizing data quickly and making 
#manual adjustments, while Python is better at automating repeitive tasks

#2. A business could use append mode to log revenue of daily sales. This would allow
#business to keep their previous sales record while also adding new entries. This 
#makes it easier to track performance over time wihtout losing past information