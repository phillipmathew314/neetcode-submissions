class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        rows, cols = len(text2), len(text1)
        grid = [[0] * cols for _ in range(rows)]
        
        for row in range(rows):
            for col in range(cols):
                top = grid[row-1][col] if row > 0 else 0
                left = grid[row][col-1] if col > 0 else 0
                val = max(top, left)
                
                if text1[col] == text2[row] and top == left:
                    grid[row][col] = val + 1
                else:
                    grid[row][col] = val
        print(grid)
        return grid[-1][-1]