class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # go through prereqs and make an adj list
        # iterate from 0 to n-1, see if there are cycles by keep track of current path
        
        # DFS SOLUTION
        # graph = defaultdict(set)
        # for child, parent in prerequisites:
        #     graph[child].add(parent)
        
        # seen = set()
        
        # def dfs(course, path):
        #     if course not in graph or course in seen:
        #         return True
        #     if course in path:
        #         return False
        #     path.add(course)
        #     for parent in graph[course]:
        #         if not dfs(parent, path):
        #             return False
        #     path.remove(course)
        #     seen.add(course)
        #     return True
        
        # for i in range(numCourses):
        #     if not dfs(i, set()):
        #         return False
        # return True

        # KAHN'S ALGO
        # count indegrees of each node
        indegrees = defaultdict(int)
        graph = defaultdict(set)
        for child, parent in prerequisites:
            graph[parent].add(child)
            indegrees[child] += 1
        q = deque()
        for course in range(numCourses):
            if course not in indegrees:
                q.append(course)
        
        seen = set()
        while q:
            course = q.popleft()
            seen.add(course)
            for parent in graph[course]:
                indegrees[parent] -= 1
                if indegrees[parent] == 0:
                    q.append(parent)

        return len(seen) == numCourses
