import json


def load_json():
    with open("config.json", "r") as file:
        config = json.load(file)
        return config


config_file = load_json()
print(f"Database host: {config_file["database"]["host"]}")
print(f"Database port: {config_file["database"]["port"]}")
print(f"Database username: {config_file["database"]["username"]}")
