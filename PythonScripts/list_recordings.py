import requests

from config import HEADERS

try:
response = requests.get(
"https://webexapis.com/v1/recordings",
headers=HEADERS
)

print(response.status_code)
print(response.json())

except Exception as e:
print(e)

