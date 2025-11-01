import requests
import time
from datetime import datetime

# URL of the application to check
URL = "https://www.youtube.com"  # Replace this with your app or any public site 

# Time interval between checks (in seconds)
CHECK_INTERVAL = 10

# Log file name
LOG_FILE = "app_health.log"

def log_message(message):
    """Write log messages with timestamp."""
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} - {message}\n")

def check_app_health():
    """Check if the application is up or down."""
    try:
        response = requests.get(URL, timeout=5)
        if response.status_code == 200:
            print(f"✅ Application is UP ({response.status_code})")
            log_message(f"✅ Application is UP ({response.status_code})")
        else:
            print(f"⚠️ Application is DOWN ({response.status_code})")
            log_message(f"⚠️ Application is DOWN ({response.status_code})")
    except requests.exceptions.RequestException as e:
        print(f"❌ Application is DOWN - Error: {e}")
        log_message(f"❌ Application is DOWN - Error: {e}")

if __name__ == "__main__":
    print("Application Health Checker Started...\n")
    while True:
        check_app_health()
        print("-" * 50)
        time.sleep(CHECK_INTERVAL)

