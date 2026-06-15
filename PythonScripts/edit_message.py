import requests

from config import HEADERS

message_id = "MESSAGE_ID"

data = {
	"text":"Edited using Python"
}

try:
	response = requests.put(
	 f"https://webexapis.com/v1/messages/Y2lzY29zcGFyazovL3VybjpURUFNOnVzLXdlc3QtMl9yL01FU1NBR0UvNjk5OGM3YTAtNjg2Mi0xMWYxLThkNjEtOTk4N2Q1NWY3MjAy",
	headers=HEADERS,
	json=data
)

print(response.status_code)
print(response.json())

except Exception as e:
print(e)


