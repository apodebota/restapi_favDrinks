import requests, json

response = requests.get('https://api.stackexchange.com/2.3/questions?order=desc&sort=activity&site=stackoverflow')
print(response)
print(response.json())
print(response.json()['items'])