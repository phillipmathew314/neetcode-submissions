class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res = 0

        dirs = [(0,1),(1,0),(-1,0),(0,-1)]
        def backtrack(row, col) -> int:
            area = 0
            if 0 <= row < len(grid) and 0 <= col < len(grid[0]) and grid[row][col] == 1:
                area += 1
                grid[row][col] = -1
                for dx, dy in dirs:
                    area += backtrack(row+dx, col+dy)
            
            return area

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    res = max(res, backtrack(r, c))
        
        return res