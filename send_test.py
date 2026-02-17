import requests

BOT_TOKEN = "8349853423:AAG-d1cXXv_E-2rWoJ0E7iPakdyJB9y1FJM"
CHAT_ID = "5405353559"

message = "✅ Test from Python — your reminder system works! Kindly check in/out on Zoho People to see the attendance status update."

url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

payload = {
    "chat_id": CHAT_ID,
    "text": message
}

response = requests.post(url, data=payload)

print(response.json())
