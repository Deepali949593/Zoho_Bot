from playwright.sync_api import sync_playwright

def get_status():
    with sync_playwright() as p:
        print("Opening Zoho...")
        browser = p.chromium.launch_persistent_context(
            user_data_dir=r"C:\Users\6767d\AppData\Local\Microsoft\Edge\User Data\Profile 1",
            headless=False
        )

        page = browser.new_page()
        
        # 1. Open Zoho People home
        page.goto("https://people.zoho.com/")
        page.wait_for_timeout(8000)
        
        print("Opening Attendance page...") 

        # 2. Click Attendance module from sidebar/top
        try:
            page.get_by_text("Attendance", exact=False).first.click()
            page.wait_for_timeout(8000)
        except:
            print("⚠ Could not auto-click Attendance")
            print("👉 Click Attendance manually once, script will continue")
            page.wait_for_timeout(15000)

        print("Reading status...") 
        # 3. Read full page text
        content = page.inner_text("body")

            # 4. Detect attendance state
        if "Check In" in content or "Check-in" in content:
            print("❌ NOT CHECKED IN")
            return "NOT_CHECKED_IN"

        elif "Present" in content or "Checked In" in content:
            print("✅ ALREADY CHECKED IN")
            return "CHECKED_IN"

        elif "Check Out" in content or "Checked Out" in content:
            print("🏁 CHECKED OUT")
            return "CHECKED_OUT"

        else:
            print("⚠ STATUS UNKNOWN")
            print(content[:600])
            return "UNKNOWN"
         

if __name__ == "__main__":
    get_status()
