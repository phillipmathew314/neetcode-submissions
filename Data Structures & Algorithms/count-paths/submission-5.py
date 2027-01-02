class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # grid = [[0] * n for _ in range(m)]
        # grid[0] = [1] * n
        # for row in range(m):
        #     grid[row][0] = 1
        prevRow = [1] * n
        curRow = None
        for row in range(1, m):
            curRow = [0] * n
            curRow[0] = 1
            for col in range(1, n):
                curRow[col] = prevRow[col] + curRow[col-1]
            prevRow = curRow
        
        return curRow[-1] if curRow else prevRow[-1]