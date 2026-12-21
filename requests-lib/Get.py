import requests

url = "https://api.github.com/users/python"
cookies = {
    "session_id": "abc123"
}


def get_text(_url_):
    response = requests.get(_url_, timeout=5)
    print(response.status_code)
    print(response.text)


def get_json(_url_):
    response = requests.get(_url_)
    data = response.json()
    print(data)


def get_cookie(_url_, _cookies_):
    response = requests.get(_url_, cookies=_cookies_)
    print(response.cookies)


if __name__ == "__main__":
    get_cookie(url, cookies)
