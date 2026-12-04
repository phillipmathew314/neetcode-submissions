class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # iterate through one by 1 - if it's a 0 or -1, then move on. if it's a 1, backtrack and mark the whole island as -1. then increment numIslands. finally return numIslands
        numIslands = 0

        dirs = [(0,1),(1,0),(-1,0),(0,-1)]
        def backtrack(row, col):
            if 0 <= row < len(grid) and 0 <= col < len(grid[0]) and grid[row][col] == "1":
                grid[row][col] = -1
                for dx, dy in dirs:
                    backtrack(row+dx, col+dy)
        
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1":
                    numIslands += 1
                    backtrack(r, c)
        
        return numIslands