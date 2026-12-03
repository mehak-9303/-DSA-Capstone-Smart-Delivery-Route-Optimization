# Smart Delivery Route Optimization System

## Overview
A menu-driven Python project that models delivery locations as a weighted graph, finds shortest paths with Dijkstra's algorithm, schedules deliveries using a greedy earliest-deadline-first approach, and visualizes routes.

## Requirements
- Python 3.9 or later
- Matplotlib

## Installation and execution
1. Open this folder in VS Code or a terminal.
2. Install the dependency:
   `python -m pip install matplotlib`
3. Run:
   `python main.py`

On Windows, if `python` does not work, try `py main.py`.

## Menu
1. Display delivery locations
2. Find shortest route (Dijkstra)
3. Generate greedy delivery schedule
4. Visualize a shortest route (saves `optimized_route.png`)
5. Run performance benchmark
6. Run validation tests
7. Add a location
8. Add a road
0. Exit

The program starts with sample locations and roads already loaded.

## Data structures
- Graph / adjacency list: stores locations and weighted roads.
- Priority queue (`heapq`): selects the next minimum-distance vertex in Dijkstra.
- Dictionaries: store coordinates, distances, predecessors and adjacency lookup.
- Lists: store paths, edges and delivery jobs.

## Algorithms and complexity
Let V be the number of locations and E the number of roads.
- Dijkstra with adjacency list and binary heap: O((V + E) log V) time; O(V + E) graph storage, plus O(V) auxiliary distance/heap storage.
- Greedy scheduling: sorts remaining deliveries by deadline at each selection and computes shortest paths. With D deliveries, a straightforward upper bound is O(D * (V + E) log V + D^2 log D) depending on repeated route calculations and sorting.
- Adding a location: average O(1) dictionary insertion.
- Adding a road: O(1) average adjacency-list append.

## Greedy scheduling note
The scheduler selects the pending delivery with the earliest deadline, computes the shortest route from the current location, records arrival time and lateness, and adds service time. This is a practical heuristic, not a guarantee of globally minimum total delivery time.

## Test cases
Run menu option 6. It checks:
- Known reachable route
- Source equals destination
- Invalid source location
- Disconnected destination

Also manually test menu options with a valid location, an unknown location, a new location and a road with zero/negative distance.

## Project structure
- `main.py` — complete connected application
- `README.md` — setup, usage and algorithm explanation
- `report.md` — short capstone report
- `data/sample_deliveries.csv` — sample delivery data
- `requirements.txt` — dependency list
- `screenshots/` — place your own execution screenshots here
