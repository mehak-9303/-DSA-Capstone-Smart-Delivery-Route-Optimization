# Capstone Project Report
## Smart Delivery Route Optimization System

### 1. Introduction
The Smart Delivery Route Optimization System is a menu-driven application developed in Python. It helps a delivery operator identify shorter paths between locations and prepare a delivery schedule using graph and optimization algorithms.

### 2. Problem Statement
Manual route planning can increase travel distance and delivery delays. The system models delivery locations and road distances so that shortest routes and a practical delivery order can be calculated efficiently.

### 3. Objectives
- Represent delivery locations and roads using a weighted graph.
- Find shortest paths using Dijkstra's algorithm.
- Use a priority queue to improve shortest-path processing.
- Schedule deliveries using a greedy earliest-deadline-first rule.
- Visualize routes and display distance, arrival and lateness metrics.
- Validate normal, invalid and disconnected cases.

### 4. Data Structures
| Data structure | Use |
|---|---|
| Weighted adjacency-list graph | Stores locations and road distances |
| Priority queue / min-heap | Selects the next closest vertex in Dijkstra |
| Dictionary (hashing) | Stores coordinates, distances and predecessor lookup |
| List / array | Stores paths, roads and delivery jobs |

### 5. Algorithms
**Dijkstra's shortest path:** Starts with distance zero at the source, repeatedly extracts the unvisited vertex with the smallest known distance, relaxes its neighboring edges and reconstructs the path using predecessor information.

**Greedy scheduling:** Repeatedly selects the pending delivery with the earliest deadline, travels to it using the shortest available path, records arrival/lateness, and includes its service time.

### 6. System Modules
1. Location and road management
2. Graph representation
3. Shortest-path calculation
4. Greedy delivery scheduling
5. Route visualization
6. Benchmarking and validation

### 7. Complexity Analysis
For V vertices and E edges, Dijkstra using an adjacency list and binary min-heap takes O((V + E) log V) time and O(V + E) graph storage. A straightforward greedy scheduler that repeatedly calculates candidate routes has an upper bound of approximately O(D(V + E) log V + D^2 log D), where D is the number of deliveries. The benchmark menu measures actual execution time on the included sample graph.

### 8. Testing
The program includes tests for a known reachable path, identical source and destination, invalid location and disconnected location. Additional manual tests can be performed by adding locations and roads through the menu.

### 9. Results
The application prints the shortest path and its distance, generates a delivery schedule with arrival and lateness values, and saves a route plot as `optimized_route.png`. Benchmark output reports total and average Dijkstra runtime for repeated runs. Actual values should be recorded from the student's computer after execution.

### 10. Real-world Applications
- E-commerce parcel delivery
- Courier and postal services
- Grocery and food delivery
- Warehouse-to-customer dispatch
- Fleet and logistics planning

### 11. Limitations and Future Scope
The current version uses fixed sample road distances and a simple greedy scheduling heuristic. Future improvements may include live traffic data, GPS integration, vehicle capacity, multiple delivery vehicles, time windows and more advanced optimization methods.

### 12. Conclusion
The project demonstrates how graphs, heaps, hashing, Dijkstra's algorithm and greedy scheduling can be integrated into one practical delivery optimization application. It provides route calculation, scheduling, visualization, testing and basic performance measurement.
