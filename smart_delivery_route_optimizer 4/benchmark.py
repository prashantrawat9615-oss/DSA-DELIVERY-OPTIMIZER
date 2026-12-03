import random
import time
from graph import DeliveryGraph


def build_random_graph(size, seed=42):
    random.seed(seed)
    graph = DeliveryGraph()
    for i in range(size):
        graph.add_location(f"N{i}")
    # A connected chain ensures every vertex is reachable.
    for i in range(size - 1):
        graph.add_road(f"N{i}", f"N{i+1}", random.randint(1, 20))
    # Add extra roads to make the network more realistic.
    for _ in range(size * 2):
        a, b = random.sample(range(size), 2)
        if f"N{a}" not in graph.neighbors(f"N{b}"):
            graph.add_road(f"N{a}", f"N{b}", random.randint(1, 30))
    return graph


def run_benchmarks():
    print("\nDIJKSTRA PERFORMANCE BENCHMARK")
    print("Nodes | Edges (approx.) | One shortest-path query (ms)")
    for size in (10, 50, 100, 250, 500):
        graph = build_random_graph(size)
        start = time.perf_counter()
        graph.shortest_path("N0", f"N{size-1}")
        elapsed_ms = (time.perf_counter() - start) * 1000
        print(f"{size:5} | {size * 3:15} | {elapsed_ms:26.4f}")
    print("\nNote: timings depend on your computer and are not fixed results.")
