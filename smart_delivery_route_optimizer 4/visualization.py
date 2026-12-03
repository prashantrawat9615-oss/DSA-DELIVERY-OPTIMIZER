def draw_route(graph, route, stops):
    """Draw a schematic network and highlight the optimized route."""
    import matplotlib.pyplot as plt

    # Fixed illustrative coordinates for the sample map.
    positions = {
        "Depot": (0, 0), "Market": (2, 2), "College": (4, 0),
        "Hospital": (2, -2), "Mall": (6, 2), "Station": (6, -2),
        "Park": (8, 0)
    }
    plt.figure(figsize=(10, 6))
    for source in graph.locations:
        for destination, distance in graph.neighbors(source).items():
            if source < destination:
                x1, y1 = positions.get(source, (0, 0))
                x2, y2 = positions.get(destination, (0, 0))
                plt.plot([x1, x2], [y1, y2], color="lightgray", linewidth=1.5)
                plt.text((x1+x2)/2, (y1+y2)/2, str(distance), fontsize=8)

    for location in graph.locations:
        x, y = positions.get(location, (0, 0))
        plt.scatter(x, y, s=120, color="steelblue", zorder=3)
        plt.text(x, y + 0.25, location, ha="center", fontsize=9)

    for first, second in zip(route, route[1:]):
        x1, y1 = positions.get(first, (0, 0))
        x2, y2 = positions.get(second, (0, 0))
        plt.plot([x1, x2], [y1, y2], color="crimson", linewidth=3, zorder=2)

    plt.title("Optimized Delivery Route (red) | Stops: " + str(len(stops)))
    plt.xlabel("Schematic X coordinate")
    plt.ylabel("Schematic Y coordinate")
    plt.grid(alpha=0.2)
    plt.tight_layout()
    plt.savefig("outputs/optimized_route.png", dpi=160)
    print("Route visualization saved to outputs/optimized_route.png")
    plt.show()
