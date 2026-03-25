import psutil
import logging
from datetime import datetime

# Configure the logging file
logging.basicConfig(
    filename='server_health.log',
    level=logging.WARNING,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Set the warning thresholds (e.g., alert if CPU is over 80%)
CPU_THRESHOLD = 80.0
MEMORY_THRESHOLD = 80.0
DISK_THRESHOLD = 90.0

def check_system_health():
    print(f"--- Server Health Check: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ---")
    
    # 1. Check CPU Usage
    cpu_usage = psutil.cpu_percent(interval=1)
    print(f"CPU Usage: {cpu_usage}%")
    if cpu_usage > CPU_THRESHOLD:
        logging.warning(f"HIGH CPU ALERT: CPU usage is at {cpu_usage}%")

    # 2. Check Memory Usage
    memory = psutil.virtual_memory()
    memory_usage = memory.percent
    print(f"Memory Usage: {memory_usage}%")
    if memory_usage > MEMORY_THRESHOLD:
        logging.warning(f"HIGH MEMORY ALERT: Memory usage is at {memory_usage}%")

    # 3. Check Disk Space
    disk = psutil.disk_usage('/')
    disk_usage = disk.percent
    print(f"Disk Usage: {disk_usage}%")
    if disk_usage > DISK_THRESHOLD:
        logging.warning(f"LOW DISK SPACE ALERT: Disk usage is at {disk_usage}%")

    print("Health check complete. See 'server_health.log' for any warnings.\n")

if __name__ == "__main__":
    check_system_health()