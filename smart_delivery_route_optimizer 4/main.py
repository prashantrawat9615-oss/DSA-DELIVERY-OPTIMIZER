from graph import DeliveryGraph
from scheduler import DeliveryScheduler
from visualization import draw_route
from benchmark import run_benchmarks
from utils import load_network, load_deliveries, print_route, print_deliveries


def show_menu():
    print("\n" + "=" * 62)
    print("          SMART DELIVERY ROUTE OPTIMIZATION SYSTEM")
    print("=" * 62)
    print("1. View delivery network")
    print("2. Find shortest path between two locations")
    print("3. Generate optimized delivery schedule")
    print("4. Visualize optimized route")
    print("5. Run performance benchmark")
    print("6. Run built-in test cases")
    print("0. Exit")


def main():
    network = load_network("data/network.json")
    deliveries = load_deliveries("data/deliveries.json")
    graph = DeliveryGraph.from_dict(network)
    scheduler = DeliveryScheduler(graph, network["depot"])

    last_schedule = None
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\nLocations:", ", ".join(graph.locations))
            print("Road connections (distance in km):")
            for source in graph.locations:
                for destination, distance in graph.neighbors(source).items():
                    if source < destination:
                        print(f"  {source:12} <-> {destination:12} : {distance:g} km")

        elif choice == "2":
            start = input("Start location: ").strip()
            end = input("Destination: ").strip()
            try:
                distance, path = graph.shortest_path(start, end)
                print_route(path, distance)
            except (ValueError, KeyError) as exc:
                print("Unable to calculate route:", exc)

        elif choice == "3":
            try:
                last_schedule = scheduler.create_schedule(deliveries)
                print_deliveries(last_schedule)
                print(f"\nTotal route distance: {last_schedule['total_distance']:.2f} km")
                print(f"Estimated travel time: {last_schedule['total_time']:.2f} minutes")
                print(f"On-time deliveries: {last_schedule['on_time']}/{len(deliveries)}")
            except ValueError as exc:
                print("Scheduling error:", exc)

        elif choice == "4":
            if last_schedule is None:
                last_schedule = scheduler.create_schedule(deliveries)
            try:
                draw_route(graph, last_schedule["route"], last_schedule["stops"])
            except ImportError:
                print("Visualization needs matplotlib. Install it using: pip install matplotlib")

        elif choice == "5":
            run_benchmarks()

        elif choice == "6":
            import unittest
            suite = unittest.defaultTestLoader.discover("tests")
            result = unittest.TextTestRunner(verbosity=2).run(suite)
            print(f"\nTests passed: {result.testsRun - len(result.failures) - len(result.errors)}/{result.testsRun}")

        elif choice == "0":
            print("Thank you for using Smart Delivery Route Optimization System.")
            break
        else:
            print("Invalid choice. Please enter a number from 0 to 6.")


if __name__ == "__main__":
    main()
