import requests

from config import HEADERS

data = {
"title":"Python Meeting",
"start":"2026-06-15T10:00:00Z",
"end":"2026-06-15T10:00:00Z"
}

try:
response = requests.post(
"https://webexapis.com/v1/meetings",
headers=HEADERS,
json=data
)

print(response.status_code)
print(response.json())

except Exception as e:
print(e)
