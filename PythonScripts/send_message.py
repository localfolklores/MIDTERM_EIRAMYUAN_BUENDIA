import requests

from config import HEADERS

room_id = "Y2lzY29zcGFyazovL3VybjpURUFNOnVzLXdlc3QtMl9yL1JPT00vMGUxZDE3NjAtNjg2MS0xMWYxLWFhNWItMTk1NjEwN2NiZDdj"

data = {
"roomId":room_id,
"text":"Hello from Python"
}

try:
	response = requests.post(
	"https://webexapis.com/v1/messages",
	headers=HEADERS,
	json=data
)

print("Status:", response.status_code)
print("response.json())

except Exception as e:
print("Error:",e)

