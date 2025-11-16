import time
import requests

URL = "https://www.sih.gov.in/"
TOKEN = "8359755490:AAFNQUDym8OkC8KOQA664JO2wMSyjdCTryI"
CHAT_ID = "6359993508"

def send_telegram(msg):
    try:
        requests.get(
            f"https://api.telegram.org/bot{TOKEN}/sendMessage",
            params={"chat_id": CHAT_ID, "text": msg}
        )
    except:
        pass

print("Render SIH Checker Started")

old_content = ""

while True:
    try:
        new_content = requests.get(URL, timeout=10).text
        if old_content and new_content != old_content:
            send_telegram("SIH RESULT UPDATED! Check now: https://www.sih.gov.in/")
        old_content = new_content
    except:
        pass

    print("Checking again in 5 minutes...")
    time.sleep(300)
