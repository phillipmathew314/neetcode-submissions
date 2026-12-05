class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r,c))

        def add(row, col):
            if 0 <= row < ROWS and 0 <= col < COLS and grid[row][col] == 1:
                grid[row][col] = 2
                q.append((row, col))
        
        dirs = [(0,1),(1,0),(0,-1),(-1,0)]
        mins = 0
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in dirs:
                    add(r+dr, c+dc)
            if q:
                mins += 1

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return -1
        return mins