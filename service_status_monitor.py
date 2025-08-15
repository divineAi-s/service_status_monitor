# Service Status Monitor (Offline Simulation)
# Simulates checking the status of a service using a mock API.

import random

def check_service_status(service_name):
    status = random.choice(["up", "down"])
    if status == "up":
        return f"{service_name} is running smoothly."
    else:
        return f"{service_name} is down. Recommended action: Restart the service."

if __name__ == "__main__":
    print("=== Service Status Monitor ===")
    service = input("Enter service name to check: ")
    result = check_service_status(service)
    print("Status:", result)
