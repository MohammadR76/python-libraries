import requests

url = "https://httpbin.org/post"

data = {
    "user_name": "Mohammad",
    "password": "123456"
}


def post_text(_url_, _data_):
    response = requests.post(_url_, _data_, time)


def post_json(_url_, _data_):
    response = requests.post(_url_, json="payload")
    print(response.status_code)


if __name__ == "__main__":
    post_json(url, data)
