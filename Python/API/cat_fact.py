import requests
import json

url = "https://catfact.ninja/fact"
response =requests.get(url)
data = response.json()
print(data["fact"])
