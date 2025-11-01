import psutil
import time
from datetime import datetime

# Define thresholds
CPU_THRESHOLD = 80  # in percent
MEMORY_THRESHOLD = 75  # in percent
DISK_THRESHOLD = 80  # in percent
LOG_FILE = "system_health.log"

def log_message(message):
    """Append messages to log file with timestamp."""
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} - {message}\n")

def check_system_health():
    """Check CPU, Memory, Disk and Process usage."""
    cpu_usage = psutil.cpu_percent(interval=1)
    memory_usage = psutil.virtual_memory().percent
    disk_usage = psutil.disk_usage('/').percent
    processes = len(psutil.pids())

    print(f"CPU Usage: {cpu_usage}%")
    print(f"Memory Usage: {memory_usage}%")
    print(f"Disk Usage: {disk_usage}%")
    print(f"Running Processes: {processes}")
    print("-" * 50)

    if cpu_usage > CPU_THRESHOLD:
        log_message(f"⚠️ High CPU usage detected: {cpu_usage}%")

    if memory_usage > MEMORY_THRESHOLD:
        log_message(f"⚠️ High Memory usage detected: {memory_usage}%")

    if disk_usage > DISK_THRESHOLD:
        log_message(f"⚠️ Disk usage is critical: {disk_usage}%")

if __name__ == "__main__":
    print("🔍 System Health Monitor Started...\n")
    while True:
        check_system_health()
        time.sleep(5)  # check every 5 seconds

