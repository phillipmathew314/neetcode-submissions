class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # either you could do bfs on adjacency list, and just count the number of times you see something new
        adjList = defaultdict(set)
        for n1, n2 in edges:
            adjList[n1].add(n2)
            adjList[n2].add(n1)
        
        def bfs(node):
            if node in seen:
                return
            seen.add(node)
            for end in adjList[node]:
                bfs(end)
        
        seen = set()
        res = 0
        for node in range(n):
            if node not in seen:
                res += 1
                bfs(node)
        
        return res
        # OR you could do a union find