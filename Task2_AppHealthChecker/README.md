# Application Health Checker (Python)

## 📘 Objective
The goal of this practical is to create a **Python-based Application Health Checker** that determines whether a given web application is **up** or **down**. 
The script periodically sends HTTP requests and logs the application’s status based on the response codes.

---

## ⚙️ Features
- Checks the health of any web application using **HTTP status codes**.
- Logs all checks with timestamps in a local file (`app_health.log`).
- Prints live status updates in the console.
- Detects if the app is:
  - ✅ **UP** — HTTP 200 OK
  - ⚠️ **DOWN** — Non-200 response
  - ❌ **DOWN** — Connection/timeout errors
- Easy to configure and run on any machine.

---

## 🧠 How It Works
The script:
1. Sends an HTTP GET request to the configured application URL.
2. Checks the response code:
   - `200` → Application is **UP**
   - Any other code or error → Application is **DOWN**
3. Logs the result with the current timestamp.
4. Waits a few seconds before repeating.

---

## 🧩 Requirements
Install Python 3 and the `requests` module:
```bash
pip install requests

