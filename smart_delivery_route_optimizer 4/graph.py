import heapq


class DeliveryGraph:
    """Undirected weighted graph: vertices are locations and weights are km."""

    def __init__(self):
        self.adjacency = {}

    @property
    def locations(self):
        return list(self.adjacency.keys())

    def add_location(self, location):
        if not isinstance(location, str) or not location.strip():
            raise ValueError("Location name must be a non-empty string.")
        self.adjacency.setdefault(location, {})

    def add_road(self, first, second, distance):
        if distance <= 0:
            raise ValueError("Road distance must be greater than zero.")
        self.add_location(first)
        self.add_location(second)
        self.adjacency[first][second] = float(distance)
        self.adjacency[second][first] = float(distance)

    def neighbors(self, location):
        if location not in self.adjacency:
            raise KeyError(f"Unknown location: {location}")
        return self.adjacency[location]

    @classmethod
    def from_dict(cls, data):
        graph = cls()
        for location in data.get("locations", []):
            graph.add_location(location)
        for road in data.get("roads", []):
            graph.add_road(road["from"], road["to"], road["distance"])
        return graph

    def shortest_path(self, start, end):
        """Dijkstra using a min-heap. Returns (distance, path)."""
        if start not in self.adjacency or end not in self.adjacency:
            raise KeyError("Start and destination must exist in the delivery network.")
        distances = {node: float("inf") for node in self.adjacency}
        previous = {}
        distances[start] = 0
        priority_queue = [(0, start)]

        while priority_queue:
            current_distance, current = heapq.heappop(priority_queue)
            if current_distance != distances[current]:
                continue
            if current == end:
                break
            for neighbor, weight in self.adjacency[current].items():
                candidate = current_distance + weight
                if candidate < distances[neighbor]:
                    distances[neighbor] = candidate
                    previous[neighbor] = current
                    heapq.heappush(priority_queue, (candidate, neighbor))

        if distances[end] == float("inf"):
            raise ValueError(f"No route exists from {start} to {end}.")

        path = []
        node = end
        while node != start:
            path.append(node)
            node = previous[node]
        path.append(start)
        path.reverse()
        return distances[end], path
