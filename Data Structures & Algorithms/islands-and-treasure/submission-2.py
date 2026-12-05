class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # you have to do simultaneous bfs from each treasure chest
        land = 2**31-1
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()
        seen = [[0]*COLS for _ in range(ROWS)]
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    seen[r][c] = 1
                    q.append((r, c))

        dirs = [(0,1),(1,0),(0,-1),(-1,0)]
        dist = 0
        while q:
            level = []
            for i in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist
                for dr, dc in dirs:
                    if 0 <= r+dr < ROWS and 0 <= c+dc < COLS and not seen[r+dr][c+dc] and grid[r+dr][c+dc] == land:
                        seen[r+dr][c+dc] = 1
                        level.append((r+dr, c+dc))
            q.extend(level)
            dist += 1