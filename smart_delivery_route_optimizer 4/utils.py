import json
from pathlib import Path


def load_network(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def load_deliveries(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def print_route(path, distance):
    print("\nShortest route:", " -> ".join(path))
    print(f"Total distance: {distance:.2f} km")


def print_deliveries(schedule):
    print("\nOPTIMIZED DELIVERY SCHEDULE")
    print("-" * 78)
    print(f"{'Order':<7}{'Delivery':<12}{'Location':<15}{'Arrival(min)':<16}{'Deadline':<12}{'Status'}")
    print("-" * 78)
    for stop in schedule["stops"]:
        status = "ON TIME" if stop["on_time"] else "LATE"
        print(f"{stop['order']:<7}{stop['delivery_id']:<12}{stop['location']:<15}"
              f"{stop['arrival_time']:<16.1f}{stop['deadline']:<12}{status}")
    print("-" * 78)
    print("Combined route:", " -> ".join(schedule["route"]))
