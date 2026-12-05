"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # you could traverse the graph and make an adj list. then iterate through the adjlist with bfs and rebuild it all. keep track of adjacency list as dict. if the key already exists, that means we've seen it and don't need to travel to it
        if not node:
            return None
        
        adjList = defaultdict(list)
        nodeMap = {}
        queue = deque([node])
        nodeMap[1] = Node(1)

        while queue:
            n = queue.popleft()
            for neighbor in n.neighbors:
                adjList[n.val].append(neighbor.val)
                if neighbor.val not in nodeMap:
                    queue.append(neighbor)
                    nodeMap[neighbor.val] = Node(neighbor.val)

        
        for i in range(1, len(adjList.keys())+1):
            nodeMap[i].neighbors = []
            for neighborVal in adjList[i]:
                nodeMap[i].neighbors.append(nodeMap[neighborVal])
        
        return nodeMap[1]

