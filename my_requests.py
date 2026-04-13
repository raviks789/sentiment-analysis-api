import requests

response = requests.post(
    "http://127.0.0.1:8000/analyze",
    json={'text': 'I love this!'}
)

print("Status:", response.status_code)
print("Raw response:", response.text)

try:
    data = response.json()
    print("JSON:", data)
except ValueError:
    print("❌ Response is not valid JSON")