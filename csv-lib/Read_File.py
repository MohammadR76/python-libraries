import csv

customer = []
with open("list.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        customer.append(row)

print(customer)
