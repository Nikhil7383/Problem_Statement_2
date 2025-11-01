# 🩺 System Health Monitoring Script

## 📘 Overview
This Python script monitors the health of a Linux system in real time.  
It checks key system metrics — **CPU usage**, **memory usage**, **disk space**, and **running processes** — and logs alerts when any of them exceed predefined safety thresholds.

---

## ⚙️ Features
- Monitors:
  - 🧠 **CPU usage**
  - 💾 **Memory usage**
  - 📂 **Disk usage**
  - ⚙️ **Running processes**
- Logs warnings in a timestamped log file when thresholds are exceeded.
- Runs continuously and checks the system every 5 seconds.
- Fully cross-platform (Linux, macOS, Windows).

---

## 🧰 Requirements

Make sure you have **Python 3.x** installed.  
Then install the required package:

```bash
pip install psutil

