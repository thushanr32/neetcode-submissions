import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = {i: [] for i in range(1,n+1)} # adjacency list which is empty by default
        min_time = 0

        # update the adj list
        for src, dest, time in times:
            adj[src].append((dest, time))

        # shortest paths 
        shortest_paths = {i: float('inf') for i in range(1,n+1)}

        # the starting node to the dest node (start,same end) -> 0
        shortest_paths[k] = 0

        heap = [(0, k)]

        while heap:
            dist_u, u = heapq.heappop(heap)

            if dist_u > shortest_paths[u]:
                continue
            
            for v, weight in adj[u]:
                upd_dist = dist_u + weight
                if upd_dist < shortest_paths[v]:
                    shortest_paths[v] = upd_dist
                heapq.heappush(heap, (upd_dist, v))
        
        if float('inf') in shortest_paths.values():
            return -1
        else:
            return max(shortest_paths.values())




        