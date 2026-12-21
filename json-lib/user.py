import json

users = [
    {"id": 1, "name": "Ali", "role": "admin"},
    {"id": 2, "name": "Fatemeh", "role": "user"},
    {"id": 3, "name": "Hossein", "role": "moderator"}
]

with open("user.json", "w", encoding="utf-8") as file:
    json.dump(users, file, ensure_ascii=False, indent=2)

with open("user.json", "r", encoding="utf-8") as file:
    loaded_file = json.load(file)

for users in loaded_file:
    print(f"{users['name']} is {users['role']}")
