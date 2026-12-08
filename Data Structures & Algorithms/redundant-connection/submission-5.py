class Solution:
    class UnionFind:
        def __init__(self, n):
            self.parents = { x:x for x in range(1, n+1) }
            self.rank = { x:1 for x in range(1, n+1) }
        
        def find(self, node):
            cur = node
            while cur != self.parents[cur]:
                cur = self.parents[cur]
            return cur
        
        def union(self, n1, n2):
            smaller, larger = n1, n2
            if self.rank[n1] > self.rank[n2]:
                smaller, larger = n2, n1
            
            pSmaller, pLarger = self.find(smaller), self.find(larger)
            self.rank[pLarger] += self.rank[pSmaller]
            self.parents[pSmaller] = pLarger

    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # you could keep track of a union find structure? if at any point you add an edge and BOTH nodes already have the same parent, then you return that edge
        res = None
        uf = self.UnionFind(len(edges))
        for n1, n2 in edges:
            p1 = uf.find(n1)
            p2 = uf.find(n2)

            if p1 == p2:
                res = [n1, n2]
            uf.union(p1, p2)
        
        return res
