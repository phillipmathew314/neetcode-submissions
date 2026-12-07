class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # cycle detection? and making sure all nodes are connected?
        # create an adjacency list
        adjList = defaultdict(set)
        for n1, n2 in edges:
            adjList[n1].add(n2)
            adjList[n2].add(n1)

        if n > 1 and len(adjList.keys()) != n:
            return False
        
        seen = set()
        def dfs(node):
            if node in seen:
                return False
            seen.add(node)
            for child in adjList[node]:
                adjList[child].remove(node)
                if not dfs(child):
                    return False
            adjList.pop(node)
            return True

        return dfs(0) and len(seen) == n