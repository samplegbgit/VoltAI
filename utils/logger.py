import csv
from datetime import datetime

def log_battery(percent):
    with open("../data/battery_log.csv", "a", newline="") as f:
        writer = csv.writer(f)

        writer.writerow([
            datetime.now(),
            percent
        ])