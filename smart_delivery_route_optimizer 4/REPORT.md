# Capstone Project Report
## Smart Delivery Route Optimization System

### 1. Abstract
This project develops a connected, menu-driven delivery route optimization application. It represents delivery locations and roads as a weighted graph, calculates shortest paths using Dijkstra's algorithm, and generates a delivery sequence using a greedy scheduling strategy. It also reports distance, estimated time, on-time deliveries, and runtime measurements.

### 2. Problem statement
A delivery operator needs to visit multiple locations while reducing road distance and respecting delivery deadlines. Manual route planning can be inefficient. The proposed system uses graph algorithms and a greedy heuristic to support route planning.

### 3. Objectives
- Model locations and roads using a graph.
- Calculate shortest paths between locations.
- Schedule deliveries using a greedy strategy and deadlines.
- Display route and performance metrics.
- Test valid, invalid, boundary, and disconnected cases.
- Analyze time and space complexity.

### 4. System design
The application is divided into modules:
- `graph.py`: graph representation and Dijkstra shortest path.
- `scheduler.py`: greedy delivery scheduling.
- `visualization.py`: optional route drawing.
- `benchmark.py`: runtime comparison on different graph sizes.
- `utils.py`: JSON loading and formatted output.
- `main.py`: menu and integration.
- `tests/`: automated unit tests.

### 5. Data structures
The adjacency dictionary stores the weighted graph. A min-heap supports Dijkstra's next-vertex selection. Dictionaries store tentative distances and predecessors. Lists store the route and pending delivery records.

### 6. Algorithms and complexity
Dijkstra with an adjacency list and binary heap: O((V+E) log V) time and O(V+E) graph space. The greedy scheduler checks pending deliveries and runs shortest-path queries; a practical upper bound is O(D²(V+E) log V), where D is the number of deliveries.

### 7. Test plan
1. Find a normal shortest path.
2. Query a location to itself.
3. Query between disconnected locations.
4. Query an unknown location.
5. Reject zero or negative road distance.
6. Schedule multiple deliveries.
7. Process an empty delivery list.
8. Run benchmarks for increasing graph sizes.

### 8. Execution
Run `python3 main.py` from the project directory. Select menu option 2 to calculate a shortest path, option 3 to generate a schedule, option 4 to draw the route, option 5 to benchmark, and option 6 to run tests.

### 9. Results
The program prints the computed route, total road distance, estimated shift time, delivery order, arrival times, deadlines, and on-time status. Benchmark values are measured on the machine at execution time and should be copied from the actual run rather than invented.

### 10. Conclusion
The project demonstrates practical use of graphs, hash maps, heaps, Dijkstra's algorithm, greedy optimization, testing, and complexity analysis in a single integrated application. The system can be extended with real maps, traffic data, multiple vehicles, and vehicle-capacity constraints.
