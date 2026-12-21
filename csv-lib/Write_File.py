import csv

data = [
    {'Name': 'Ali', 'Age': 25, 'City': 'Tehran'},
    {'Name': 'Sara', 'Age': 30, 'City': 'Shiraz'},
    {'Name': 'Reza', 'Age': 22, 'City': 'Tabriz'}
]

field = [i for i in data[0].keys()]

with open("list.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, field)
    writer.writeheader()
    writer.writerows(data)

print("File is printed")

