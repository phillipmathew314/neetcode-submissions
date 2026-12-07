class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegrees = defaultdict(int)
        graph = defaultdict(list)

        for child, parent in prerequisites:
            indegrees[child] += 1
            graph[parent].append(child)
        
        q = deque()
        for i in range(numCourses):
            if i not in indegrees:
                q.append(i)
        
        res = []
        while q:
            course = q.popleft()
            res.append(course)

            for child in graph[course]:
                indegrees[child] -= 1
                if indegrees[child] == 0:
                    q.append(child)
        
        return res if len(res) == numCourses else []