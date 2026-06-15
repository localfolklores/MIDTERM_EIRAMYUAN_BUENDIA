import requests

from config import HEADERS

data = {
"roomID":"Y2lzY29zcGFyazovL3VybjpURUFNOnVzLXdlc3QtMl9yL1JPT00vMGUxZDE3NjAtNjg2MS0xMWYxLWFhNWItMTk1NjEwN2NiZDdj"
"personEmail":"moraljim50@gmail.com"
}

try:
	response = requests.post(
	"https://webexapis.com/v1/memberships",
	headers=HEADERS,
	json=data
)

print(response.status_code)
print(response.json())

except Exception as e:
print(e)
