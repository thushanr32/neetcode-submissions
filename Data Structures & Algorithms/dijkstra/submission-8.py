from typing import List, Dict

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = {i: [] for i in range(n)}

        for source, dest, weight in edges:
            adj[source].append((dest, weight))

        shortest_paths = {i: float('inf') for i in range(n)}
        shortest_paths[src] = 0

        unvisited_set = set(range(n))

        while unvisited_set:
            min_dist = float('inf')
            min_node = None

            for node in unvisited_set:
                if shortest_paths[node] < min_dist:
                    min_dist = shortest_paths[node]
                    min_node = node

            if min_node is None:
                break

            for dest, weight in adj[min_node]:
                upd_dist = shortest_paths[min_node] + weight
                if upd_dist < shortest_paths[dest]:
                    shortest_paths[dest] = upd_dist

            unvisited_set.remove(min_node)

        for (node, weight) in shortest_paths.items():
            if weight == float('inf'):
                shortest_paths[node] = -1

        return shortest_paths
