class DeliveryScheduler:
    """
    Greedy nearest-feasible-stop scheduling.
    At each step, choose the unserved delivery with the smallest shortest-path
    distance from the current location among deliveries whose deadline can
    still be met. If none are feasible, choose the earliest deadline first.
    """

    def __init__(self, graph, depot, average_speed_kmph=30):
        if average_speed_kmph <= 0:
            raise ValueError("Average speed must be positive.")
        if depot not in graph.locations:
            raise ValueError("Depot must be a location in the graph.")
        self.graph = graph
        self.depot = depot
        self.speed = average_speed_kmph

    def create_schedule(self, deliveries):
        if not deliveries:
            return {"stops": [], "route": [self.depot], "total_distance": 0.0,
                    "total_time": 0.0, "on_time": 0}

        pending = [dict(item) for item in deliveries]
        for item in pending:
            if item["location"] not in self.graph.locations:
                raise ValueError(f"Unknown delivery location: {item['location']}")
            if item["deadline"] < 0 or item["service_time"] < 0:
                raise ValueError("Deadline and service time cannot be negative.")

        current = self.depot
        elapsed = 0.0
        total_distance = 0.0
        route = [self.depot]
        stops = []

        while pending:
            candidates = []
            for item in pending:
                distance, path = self.graph.shortest_path(current, item["location"])
                travel_minutes = distance / self.speed * 60
                arrival = elapsed + travel_minutes
                if arrival <= item["deadline"]:
                    candidates.append((distance, item["deadline"], item, path, arrival))

            if candidates:
                distance, _, selected, path, arrival = min(candidates, key=lambda x: (x[0], x[1]))
            else:
                # No remaining stop can meet its deadline: prioritize earliest deadline.
                selected = min(pending, key=lambda x: x["deadline"])
                distance, path = self.graph.shortest_path(current, selected["location"])
                arrival = elapsed + distance / self.speed * 60

            total_distance += distance
            elapsed = arrival
            on_time = elapsed <= selected["deadline"]
            stops.append({
                "order": len(stops) + 1,
                "delivery_id": selected["id"],
                "location": selected["location"],
                "arrival_time": elapsed,
                "deadline": selected["deadline"],
                "on_time": on_time,
                "path": path
            })
            route.extend(path[1:])
            elapsed += selected["service_time"]
            current = selected["location"]
            pending.remove(selected)

        return {
            "stops": stops,
            "route": route,
            "total_distance": total_distance,
            "total_time": elapsed,
            "on_time": sum(stop["on_time"] for stop in stops)
        }
