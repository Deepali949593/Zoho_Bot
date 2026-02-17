from fastmcp import FastMCP
import requests
import os
import time
import threading
from datetime import datetime
import pytz

try:
    from zoho_check import get_status
except (ImportError, ModuleNotFoundError):
    def get_status():
        return "UNKNOWN"

mcp = FastMCP("Attendance Reminder MCP")

BOT_TOKEN = os.getenv("BOT_TOKEN", "8349853423:AAG-d1cXXv_E-2rWoJ0E7iPakdyJB9y1FJM")
CHAT_ID = os.getenv("CHAT_ID", "5405353559")

india = pytz.timezone("Asia/Kolkata")


# ---------- TELEGRAM ----------
def send_message(text: str):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": text})
    print("Sent:", text)

@mcp.tool()
def send_telegram_reminder(message: str) -> str:
    send_message(message)
    return "Message sent"

@mcp.tool()
def check_zoho_attendance() -> str:
    """
    Check Zoho attendance status and notify on Telegram.

    This tool:
    - Opens Zoho People via saved login session
    - Detects whether user is checked in / not / checked out
    - Sends a Telegram message with result
    - Returns the attendance status

    Use when the user asks to check attendance,
    verify check-in, or confirm checkout.
    """

    status = get_status()

    if status == "NOT_CHECKED_IN":
        msg = "❌ You are NOT checked in on Zoho."
    elif status == "CHECKED_IN":
        msg = "✅ You are already checked in."
    elif status == "CHECKED_OUT":
        msg = "🏁 You have checked out for today."
    else:
        msg = "⚠ Unable to determine Zoho attendance status."

    send_message(msg)
    return msg



# ---------- SCHEDULER ----------
def scheduler():

    print("Scheduler running...")

    morning_done = None
    evening_done = None

    while True:
        now = datetime.now(india)

        # ✅ 8:50 compulsory check-in reminder
        if now.hour == 20 and now.minute == 50 and morning_done != now.date():
            send_message("⏰ 8:50 Reminder: Please check in on Zoho.")
            morning_done = now.date()

        # ✅ 9:00 check status
        if now.hour == 9 and now.minute == 0:
            status = get_status()
            print("Morning status:", status)

            if status == "NOT_CHECKED_IN":
                send_message("⚠ You still haven't checked in. Please check in now.")

        # ✅ 6:00 compulsory checkout reminder
        if now.hour == 18 and now.minute == 0 and evening_done != now.date():
            send_message("⏰ 6:00 Reminder: Please check out on Zoho.")
            evening_done = now.date()

        # ✅ 6:05 check checkout
        if now.hour == 18 and now.minute == 5:

            status = get_status()
            print("Evening status:", status)

            if status != "CHECKED_OUT":
                send_message("⚠ You haven't checked out yet. Please check out.")

        time.sleep(30)


# ---------- MAIN ----------
if __name__ == "__main__":
    threading.Thread(target=scheduler, daemon=True).start()
    mcp.run()
