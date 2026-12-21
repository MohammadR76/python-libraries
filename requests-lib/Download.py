import requests

url = "https://bitcoin.org/bitcoin.pdf"

response = requests.get(url)

with open("file.pdf", "wb") as file:
    file.write(response.content)

