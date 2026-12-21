import json

data = {
    "name": "ali",
    "age": 28,
    "city": "Tehran",
    "email": "ali@example.com"
}
with open("sorted.json", "w", encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=2,
              sort_keys=True)
