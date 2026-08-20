class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # building the graph
        graph = {i : [] for i in range(numCourses)} # initial adj

        # update the adj
        for (goal, preq) in prerequisites:
            graph[preq].append(goal)

        # keep track of the state of the node/course
        states = [0] * numCourses
        # want to keep track of the nodes used while traversing
        nodes_used = set()
        # output list
        output = [] 
        # run dfs on a given node
        def dfs(course_node):
            if states[course_node] == 1:
                return False
            if states[course_node] == 2:
                return True
            
            states[course_node] = 1
            for adj in graph[course_node]:
                if not dfs(adj):
                    return False

            states[course_node] = 2
            output.append(course_node)

            return True

        for course in range(numCourses):
            if not dfs(course):
                return []

        # append the courses not in the prerequisites at the end
        for course in range(numCourses):
            if course not in nodes_used:
                output.append(course)

        # return the output
        return output[::-1]
        