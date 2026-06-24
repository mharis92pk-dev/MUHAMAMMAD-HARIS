import heapq
from typing import Dict, List, Tuple

class RouteOptimizer:
    def __init__(self):
        # Graph represented using an Adjacency List: { Node: [(Neighbor, Distance)] }
        self.graph: Dict[str, List[Tuple[str, int]]] = {}

    def add_location(self, location: str):
        """Adds a new intersection/location node to the map graph."""
        if location not in self.graph:
            self.graph[location] = []

    def add_road(self, start: str, end: str, distance: int):
        """Creates a bidirectional weighted edge representing a road."""
        self.add_location(start)
        self.add_location(end)
        self.graph[start].append((end, distance))
        self.graph[end].append((start, distance))  # Undirected network

    def find_shortest_route(self, start: str, target: str) -> Tuple[float, List[str]]:
        """Computes the shortest path using Dijkstra's Algorithm & a Min-Heap."""
        if start not in self.graph or target not in self.graph:
            return float('inf'), []

        # Min-Heap priority queue elements format: (total_accumulated_distance, current_node, path_history_list)
        priority_queue = [(0, start, [start])]
        visited_nodes = set()

        while priority_queue:
            # Greedily extract the node with the minimum distance
            current_distance, current_node, path = heapq.heappop(priority_queue)

            # Skip processing if node has already been visited
            if current_node in visited_nodes:
                continue
            visited_nodes.add(current_node)

            # Target Found condition
            if current_node == target:
                return current_distance, path

            # Relax neighboring edges
            for neighbor, road_length in self.graph[current_node]:
                if neighbor not in visited_nodes:
                    next_distance = current_distance + road_length
                    heapq.heappush(priority_queue, (next_distance, neighbor, path + [neighbor]))
        
        return float('inf'), []  # Target unreachable

# ==========================================
# LIVE DEMONSTRATION & TESTING FOR CLASS
# ==========================================
if __name__ == "__main__":
    print("--- Initializing Smart City Route Optimization Engine ---")
    optimizer = RouteOptimizer()
    
    # Building the graph network (Intersections & distances)
    optimizer.add_road("Station-A", "Station-B", 4)
    optimizer.add_road("Station-A", "Station-C", 2)
    optimizer.add_road("Station-B", "Station-C", 1)
    optimizer.add_road("Station-B", "Station-D", 5)
    optimizer.add_road("Station-C", "Station-D", 8)
    optimizer.add_road("Station-C", "Station-E", 10)
    optimizer.add_road("Station-D", "Station-E", 2)
    
    start_point = "Station-A"
    end_point = "Station-E"
    
    # Executing the core Data Structure algorithm
    total_cost, optimal_path = optimizer.find_shortest_route(start_point, end_point)
    
    print("\n[Execution Results]")
    print(f"Origin Point      : {start_point}")
    print(f"Destination Point : {end_point}")
    print(f"Optimized Path    : {' -> '.join(optimal_path)}")
    print(f"Total Distance    : {total_cost} km")