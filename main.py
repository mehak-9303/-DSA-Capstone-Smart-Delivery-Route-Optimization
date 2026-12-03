"""
Smart Delivery Route Optimization System
Algorithms: Dijkstra (shortest path), Greedy scheduling (earliest deadline first),
Priority Queue (heapq), Graph (adjacency list), Hashing (dictionaries).
Run: python main.py
"""
import heapq
import csv
import time
from collections import defaultdict

# Weighted undirected graph: location -> [(neighbor, distance_km), ...]
graph = defaultdict(list)
locations = {}
deliveries = []

def add_location(name, x, y):
    locations[name] = (float(x), float(y))
    graph[name]  # ensure node exists

def add_road(a, b, distance):
    if a not in locations or b not in locations:
        raise ValueError("Both locations must exist before adding a road.")
    distance = float(distance)
    if distance <= 0:
        raise ValueError("Road distance must be greater than zero.")
    graph[a].append((b, distance))
    graph[b].append((a, distance))

def load_sample_data():
    graph.clear()
    locations.clear()
    deliveries.clear()
    sample = {
        "Warehouse": (0, 0), "Mall": (2, 1), "Hospital": (4, 2),
        "School": (1, 4), "Airport": (6, 1), "Market": (3, 5),
        "Library": (6, 5), "Park": (8, 3)
    }
    for name, (x, y) in sample.items():
        add_location(name, x, y)
    roads = [
        ("Warehouse", "Mall", 4), ("Warehouse", "School", 5),
        ("Mall", "Hospital", 3), ("Mall", "School", 2),
        ("Mall", "Airport", 7), ("School", "Market", 4),
        ("Hospital", "Airport", 3), ("Hospital", "Market", 5),
        ("Airport", "Park", 4), ("Market", "Library", 3),
        ("Library", "Park", 3), ("Market", "Park", 6)
    ]
    for a, b, d in roads:
        add_road(a, b, d)
    deliveries.extend([
        {"id": "D1", "destination": "Mall", "deadline": 10, "service": 2},
        {"id": "D2", "destination": "Hospital", "deadline": 15, "service": 3},
        {"id": "D3", "destination": "School", "deadline": 8, "service": 2},
        {"id": "D4", "destination": "Airport", "deadline": 20, "service": 2},
        {"id": "D5", "destination": "Market", "deadline": 13, "service": 2},
    ])

def dijkstra(start):
    if start not in locations:
        raise ValueError(f"Unknown location: {start}")
    distances = {node: float("inf") for node in locations}
    previous = {}
    distances[start] = 0
    pq = [(0, start)]
    while pq:
        current_distance, current = heapq.heappop(pq)
        if current_distance != distances[current]:
            continue
        for neighbor, weight in graph[current]:
            new_distance = current_distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current
                heapq.heappush(pq, (new_distance, neighbor))
    return distances, previous

def get_path(start, end, previous):
    if start == end:
        return [start]
    if end not in previous:
        return []
    path = [end]
    while path[-1] != start:
        parent = previous.get(path[-1])
        if parent is None:
            return []
        path.append(parent)
    return list(reversed(path))

def shortest_route(start, end):
    distances, previous = dijkstra(start)
    path = get_path(start, end, previous)
    return path, distances.get(end, float("inf"))

def greedy_schedule():
    """Earliest-deadline-first greedy scheduling, with travel time between stops."""
    if "Warehouse" not in locations:
        return [], 0
    remaining = deliveries.copy()
    current = "Warehouse"
    elapsed = 0.0
    plan = []
    while remaining:
        reachable = []
        for job in remaining:
            path, distance = shortest_route(current, job["destination"])
            if path:
                reachable.append((job["deadline"], job, distance, path))
        if not reachable:
            break
        reachable.sort(key=lambda item: item[0])  # greedy: earliest deadline first
        _, job, distance, path = reachable[0]
        elapsed += distance
        lateness = max(0, elapsed - job["deadline"])
        plan.append({
            "id": job["id"], "destination": job["destination"],
            "path": path, "distance": distance, "arrival": elapsed,
            "deadline": job["deadline"], "lateness": lateness
        })
        elapsed += job["service"]
        current = job["destination"]
        remaining.remove(job)
    return plan, elapsed

def visualize_route(path):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Matplotlib missing. Run: pip install matplotlib")
        return
    if not path:
        print("No route to visualize.")
        return
    # Draw all road connections
    for node, edges in graph.items():
        for neighbor, _ in edges:
            if node < neighbor:
                x1, y1 = locations[node]
                x2, y2 = locations[neighbor]
                plt.plot([x1, x2], [y1, y2], color="lightgray", linewidth=1)
    for name, (x, y) in locations.items():
        plt.scatter(x, y, color="steelblue", s=55)
        plt.text(x + 0.08, y + 0.08, name, fontsize=8)
    route_x = [locations[n][0] for n in path]
    route_y = [locations[n][1] for n in path]
    plt.plot(route_x, route_y, marker="o", color="crimson", linewidth=3, label="Optimized route")
    plt.title("Smart Delivery Route Optimization")
    plt.xlabel("Map X coordinate")
    plt.ylabel("Map Y coordinate")
    plt.grid(alpha=0.2)
    plt.legend()
    plt.tight_layout()
    plt.savefig("optimized_route.png", dpi=160)
    plt.show()
    print("Route visualization saved as optimized_route.png")

def show_locations():
    print("\nDelivery locations:")
    for name in locations:
        print(f" - {name}")

def show_schedule():
    plan, total_time = greedy_schedule()
    if not plan:
        print("No delivery schedule available.")
        return
    print("\nGREEDY DELIVERY SCHEDULE (earliest deadline first)")
    print("-" * 78)
    print(f"{'ID':<5}{'Destination':<15}{'Route':<29}{'Distance':<10}{'Arrival':<9}{'Late'}")
    total_distance = 0
    on_time = 0
    for item in plan:
        route = " -> ".join(item["path"])
        print(f"{item['id']:<5}{item['destination']:<15}{route:<29}"
              f"{item['distance']:<10.1f}{item['arrival']:<9.1f}{item['lateness']:.1f}")
        total_distance += item["distance"]
        if item["lateness"] == 0:
            on_time += 1
    print("-" * 78)
    print(f"Total travel distance: {total_distance:.1f} km")
    print(f"Total elapsed time (including service): {total_time:.1f}")
    print(f"On-time deliveries: {on_time}/{len(plan)}")

def benchmark():
    # Repeat shortest-path computation to show a simple runtime measurement.
    start = "Warehouse"
    if start not in locations:
        print("Load sample data first.")
        return
    t0 = time.perf_counter()
    runs = 1000
    for _ in range(runs):
        dijkstra(start)
    elapsed_ms = (time.perf_counter() - t0) * 1000
    print(f"\nBenchmark: {runs} Dijkstra runs on {len(locations)} vertices")
    print(f"Total runtime: {elapsed_ms:.3f} ms")
    print(f"Average per run: {elapsed_ms / runs:.6f} ms")

def run_tests():
    print("\nRUNNING VALIDATION TESTS")
    # Test 1: known reachable path
    path, dist = shortest_route("Warehouse", "Mall")
    assert path and dist == 4
    print("[PASS] Shortest route Warehouse -> Mall")
    # Test 2: same source and destination
    path, dist = shortest_route("Warehouse", "Warehouse")
    assert path == ["Warehouse"] and dist == 0
    print("[PASS] Source equals destination")
    # Test 3: invalid location
    try:
        shortest_route("Unknown", "Mall")
        raise AssertionError("Invalid location was not rejected")
    except ValueError:
        print("[PASS] Invalid location handled")
    # Test 4: disconnected graph
    add_location("Isolated", 10, 10)
    path, dist = shortest_route("Warehouse", "Isolated")
    assert path == [] and dist == float("inf")
    print("[PASS] Disconnected location handled")
    locations.pop("Isolated", None)
    graph.pop("Isolated", None)
    print("All tests passed.")

def main():
    load_sample_data()
    print("=" * 58)
    print(" SMART DELIVERY ROUTE OPTIMIZATION SYSTEM")
    print("=" * 58)
    while True:
        print("""
1. Display delivery locations
2. Find shortest route (Dijkstra)
3. Generate greedy delivery schedule
4. Visualize a shortest route
5. Run performance benchmark
6. Run validation test cases
7. Add a new location
8. Add a road between locations
0. Exit
""")
        choice = input("Enter your choice: ").strip()
        try:
            if choice == "1":
                show_locations()
            elif choice == "2":
                start = input("Start location: ").strip()
                end = input("Destination: ").strip()
                path, distance = shortest_route(start, end)
                if path:
                    print("Optimized route:", " -> ".join(path))
                    print(f"Shortest distance: {distance:.1f} km")
                else:
                    print("No route exists between these locations.")
            elif choice == "3":
                show_schedule()
            elif choice == "4":
                start = input("Start location: ").strip()
                end = input("Destination: ").strip()
                path, distance = shortest_route(start, end)
                if path:
                    print("Route:", " -> ".join(path), f"({distance:.1f} km)")
                    visualize_route(path)
                else:
                    print("No route exists.")
            elif choice == "5":
                benchmark()
            elif choice == "6":
                run_tests()
            elif choice == "7":
                name = input("New location name: ").strip()
                if not name or name in locations:
                    print("Name cannot be empty or already exist.")
                    continue
                x = float(input("Map X coordinate: "))
                y = float(input("Map Y coordinate: "))
                add_location(name, x, y)
                print("Location added.")
            elif choice == "8":
                a = input("First location: ").strip()
                b = input("Second location: ").strip()
                d = float(input("Distance in km: "))
                add_road(a, b, d)
                print("Road added in both directions.")
            elif choice == "0":
                print("Thank you for using the Smart Delivery System.")
                break
            else:
                print("Invalid choice. Please enter 0 to 8.")
        except ValueError as error:
            print("Input error:", error)
        except Exception as error:
            print("Unexpected error:", error)

if __name__ == "__main__":
    main()
