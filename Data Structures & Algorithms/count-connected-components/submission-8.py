class Solution:
    class UnionFind:
        def __init__(self, n: int):
            self.rank = { x:1 for x in range(n)}
            self.parents = { x:x for x in range(n)}
        
        def find(self, node):
            if self.parents[node] != node:
                return self.find(self.parents[node])
            return node
        
        def union(self, node1, node2):
            node1Parent = self.find(node1)
            node2Parent = self.find(node2)
            smaller, larger = node1Parent, node2Parent
            if self.rank[node2Parent] < self.rank[node1Parent]:
                smaller, larger = larger, smaller
            
            self.parents[smaller] = larger
            self.rank[larger] += self.rank[smaller]

    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # either you could do bfs on adjacency list, and just count the number of times you see something new
        # adjList = defaultdict(set)
        # for n1, n2 in edges:
        #     adjList[n1].add(n2)
        #     adjList[n2].add(n1)
        
        # def bfs(node):
        #     if node in seen:
        #         return
        #     seen.add(node)
        #     for end in adjList[node]:
        #         bfs(end)
        
        # seen = set()
        # res = 0
        # for node in range(n):
        #     if node not in seen:
        #         res += 1
        #         bfs(node)
        
        # return res
        # OR you could do a union find
        uf = self.UnionFind(n)
        for n1, n2 in edges:
            uf.union(n1, n2)
        
        return sum([1 for parent in uf.parents if parent == uf.parents[parent]])

