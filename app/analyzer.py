import psutil

def battery_report():
    battery = psutil.sensors_battery()

    if battery is None:
        print("Battery information not available.")
        return

    print("\n--- VoltAI Battery Report ---\n")

    print("Battery Percentage:", battery.percent, "%")
    print("Charging:", battery.power_plugged)

    if battery.secsleft > 0:
        print("Estimated Time Left:", round(battery.secsleft / 3600, 2), "hours")

    if battery.percent < 20:
        print("Low Battery")
    elif battery.percent > 80:
        print("Battery Level Good")