class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # at each cell, do DFS to the other ocean
        ROWS, COLS = len(heights), len(heights[0])
        pacific = set()
        atlantic = set()

        dirs = ((0,1),(1,0),(0,-1),(-1,0))
        def pacific_dfs(r, c, parent):
            if 0 <= r < ROWS and 0 <= c < COLS and (r, c) not in pacific and heights[r][c] >= parent:
                pacific.add((r, c))
                for dr, dc in dirs:
                    pacific_dfs(r+dr, c+dc, heights[r][c])

        def atlantic_dfs(r, c, parent):
            if 0 <= r < ROWS and 0 <= c < COLS and (r, c) not in atlantic and heights[r][c] >= parent:
                atlantic.add((r, c))
                for dr, dc in dirs:
                    atlantic_dfs(r+dr, c+dc, heights[r][c])

        for c in range(COLS):
            pacific_dfs(0, c, 0)
            atlantic_dfs(ROWS-1, c, 0)

        for r in range(ROWS):
            pacific_dfs(r, 0, 0)
            atlantic_dfs(r, COLS-1, 0)
        
        return[[r, c] for r, c in pacific & atlantic]