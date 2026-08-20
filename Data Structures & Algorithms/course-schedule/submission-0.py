class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph_rep = {i : [] for i in range(numCourses)}

        for (goal, preq) in prerequisites:
            graph_rep[preq].append(goal)

        visit_state = [0] * (numCourses)

        def dfs(start_node):
            if visit_state[start_node] == 1:
                return False
            if visit_state[start_node] == 2:
                return True
            
            visit_state[start_node] = 1
            for adj in graph_rep[start_node]:
                dfs_rval = dfs(adj)
                if not dfs_rval:
                    return False
            
            visit_state[start_node] = 2
            return True

        for course in range(numCourses):
            rval = dfs(course)
            if not rval:
                return False
        
        return True
            
            
            
        