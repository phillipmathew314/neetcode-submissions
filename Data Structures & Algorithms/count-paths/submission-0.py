class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        grid = [[0] * n for _ in range(m)]
        grid[0] = [1] * n
        for row in range(m):
            grid[row][0] = 1
        
        for row in range(1, m):
            for col in range(1, n):
                grid[row][col] = grid[row-1][col] + grid[row][col-1]
        
        return grid[-1][-1]