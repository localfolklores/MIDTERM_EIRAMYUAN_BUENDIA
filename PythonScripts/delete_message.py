import requests

from config import HEADERS

message_id "Y2lzY29zcGFyazovL3VybjpURUFNOnVzLXdlc3QtMl9yL01FU1NBR0UvNjk5OGM3YTAtNjg2Mi0xMWYxLThkNjEtOTk4N2Q1NWY3MjAy"

try:
response = requests.delete(
f"https://webexapis.com/v1/messages/Y2lzY29zcGFyazovL3VybjpURUFNOnVzLXdlc3QtMl9yL01FU1NBR0UvNjk5OGM3YTAtNjg2Mi0xMWYxLThkNjEtOTk4N2Q1NWY3MjAy",
headers=HEADERS
)

print(response.status_code)

except Exception as e:
print(e)
