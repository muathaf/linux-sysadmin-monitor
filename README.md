# Linux Server Health Monitor 🖥️📊

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Linux](https://img.shields.io/badge/Linux-Ready-FCC624.svg)
![SysAdmin](https://img.shields.io/badge/SysAdmin-Automation-FF4B4B.svg)

## Overview
This repository contains a lightweight, automated **Python monitoring script** designed for Linux server environments. 

It proactively checks critical system resources (CPU, Memory, and Disk Space) against defined thresholds and automatically generates alerts in a local log file if any metric exceeds safe operational limits.

## 🛠️ Tech Stack & Concepts
* **Language:** Python 3
* **Libraries:** `psutil`, `logging`
* **Concepts Demonstrated:** Infrastructure monitoring, automated alerting, log management, resource utilization tracking.

## ⚙️ How it Works
When executed (manually or via a `cron` job), the script:
1. Polls the OS for current CPU usage (%).
2. Checks total vs. available Virtual Memory.
3. Calculates total root partition Disk Space.
4. If any metric crosses the predefined safety threshold (e.g., CPU > 80%), it appends a `WARNING` flag with a timestamp to `server_health.log` for administrator review.

## 🚀 Running it Locally
To test this monitoring script on your local machine:

```bash
# Clone the repository
git clone [https://github.com/muathaf/linux-sysadmin-monitor.git](https://github.com/muathaf/linux-sysadmin-monitor.git)
cd linux-sysadmin-monitor

# Install dependencies
pip install -r requirements.txt

# Run the monitor
python3 monitor.py
