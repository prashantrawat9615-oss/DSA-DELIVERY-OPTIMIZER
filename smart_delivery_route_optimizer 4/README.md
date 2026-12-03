# Smart Delivery Route Optimization System

A menu-driven Python capstone project that models delivery locations as a weighted graph, finds shortest paths with Dijkstra's algorithm, creates a greedy delivery schedule, visualizes the route, and benchmarks performance.

## 1. Features

- Weighted, undirected graph for delivery locations and roads.
- Dijkstra's shortest-path algorithm using a min-heap (`heapq`).
- Greedy nearest-feasible delivery scheduling with deadline handling.
- Route distance, estimated travel time, and on-time delivery metrics.
- Optional route plot saved as `outputs/optimized_route.png`.
- Performance benchmark for multiple graph sizes.
- Unit tests for valid, invalid, boundary, and disconnected cases.

## 2. Requirements

- Python 3.10 or newer.
- No external package is needed for the core program.
- `matplotlib` is optional and required only for route visualization.

## 3. Run the project

Open Terminal in this project folder:

```bash
python3 main.py
```

Choose an option from the menu. The sample data is loaded from `data/network.json` and `data/deliveries.json`.

To enable the route graph:

```bash
python3 -m pip install matplotlib
```

Then choose menu option 4.

## 4. Project structure

```text
smart_delivery_route_optimizer/
├── main.py
├── graph.py
├── scheduler.py
├── benchmark.py
├── visualization.py
├── utils.py
├── data/
│   ├── network.json
│   └── deliveries.json
├── tests/
│   ├── test_graph.py
│   └── test_scheduler.py
├── outputs/
└── README.md
```

## 5. Data structures and algorithms

| Structure / algorithm | Use in this project |
|---|---|
| Adjacency dictionary (graph + hash map) | Stores each location and its connected roads |
| Min-heap / priority queue | Selects the next closest unsettled vertex in Dijkstra |
| Dictionary | Stores shortest distances and previous vertices |
| List / array-like sequence | Stores route, pending deliveries, and schedule |
| Dijkstra's algorithm | Computes shortest road distance |
| Greedy scheduling | Chooses nearest delivery that can still meet its deadline |

## 6. Algorithm explanation

### Dijkstra
1. Set source distance to 0 and all other distances to infinity.
2. Insert the source into a min-heap.
3. Remove the vertex with the smallest tentative distance.
4. Relax its outgoing edges.
5. Continue until the destination is finalized or the heap is empty.
6. Reconstruct the route using the `previous` dictionary.

With an adjacency list and binary heap, time complexity is **O((V + E) log V)** and space complexity is **O(V + E)**.

### Greedy scheduler
At each delivery stop, calculate shortest paths to all pending delivery locations. Select the nearest stop that can still meet its deadline. If no pending delivery is feasible, select the one with the earliest deadline. This is a practical heuristic, not a guaranteed globally optimal solution.

If there are D deliveries, the scheduler performs up to D(D+1)/2 shortest-path queries. A useful upper bound is **O(D² (V + E) log V)**. The graph storage is **O(V + E)**; scheduling additionally stores O(D + V) working data per query.

## 7. Sample input meaning

- Road distance is measured in kilometres.
- Average delivery vehicle speed is set to 30 km/h in `main.py`.
- Deadline and arrival time are measured in minutes from the start of the delivery shift.
- Service time is the time spent handing over a parcel at a stop.

Edit the JSON files to add locations, roads, or deliveries. Every road must have a positive distance and every delivery location must exist in the network.

## 8. Testing

Run built-in tests using menu option 6, or directly:

```bash
python3 -m unittest discover -s tests -v
```

Test cases cover shortest path, same source and destination, disconnected locations, unknown locations, invalid road distance, normal scheduling, and an empty delivery list.

## 9. Limitations and future scope

- The sample road map is illustrative and does not use live GPS or traffic.
- The greedy scheduler is a heuristic; it may not find the globally best schedule.
- The model assumes one delivery vehicle and a constant average speed.
- Future improvements: live maps/traffic APIs, multiple vehicles, vehicle capacity, time windows, and comparison with an exact optimization solver.

## 10. Viva points

**Why graph?** Locations are vertices and roads are weighted edges.

**Why Dijkstra?** Road distances are non-negative, so Dijkstra finds a shortest path.

**Why heap?** It efficiently retrieves the smallest tentative distance.

**Why greedy?** It makes a locally efficient next-stop decision without checking every possible delivery order.

**Is the greedy schedule always optimal?** No. It is a heuristic and may not produce the globally shortest route or maximum on-time count.

**What is the difference between shortest path and delivery scheduling?** Shortest path finds the best path between two locations; scheduling decides the order in which multiple deliveries are visited.
