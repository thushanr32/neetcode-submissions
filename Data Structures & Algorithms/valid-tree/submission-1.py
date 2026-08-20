class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # every tree must have (n-1) edges (if not -> return False immediately)
        if len(edges) != n -1:
            return False

        graph = {i : [] for i in range(n)} # setup the graph adj list

        # initalize the graph by looping
        for (start, end) in edges:
            graph[start].append(end)
            graph[end].append(start)

        # now do the processing
        visited_nodes = set()
        def dfs(node, parent):
            # detect a cycle
            if node in visited_nodes:
                return False
            
            # add the node to the current visited_nodes set
            visited_nodes.add(node)

            # loop through the adjencies
            for adj in graph[node]:
                if adj == parent:
                    continue
                dfs_rval = dfs(adj, node)
                if not dfs_rval:
                    return False
                    
            return True

        rval = dfs(0, -1)

        if len(visited_nodes) == n:
            return True
        else:
            return False


        

        