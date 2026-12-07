class Solution:
    def solve(self, board: List[List[str]]) -> None:
        # first, find islands that are connected to borders. keep them as O but mark them as seen separately
        # then, find islands that are not connected to borders if any. do a dfs on these and mark as X
        seen = set()
        ROWS, COLS = len(board), len(board[0])
        dirs = ((0,1),(1,0),(-1,0),(0,-1))
        q = deque()
        
        def addUnsurroundedIsland(r, c):
            if 0 <= r < ROWS and 0 <= c < COLS and (r, c) not in seen and board[r][c] == 'O':
                q.append((r,c))

        for r in range(ROWS):
            addUnsurroundedIsland(r, 0)
            addUnsurroundedIsland(r, COLS-1)
        
        for c in range(COLS):
            addUnsurroundedIsland(0, c)
            addUnsurroundedIsland(ROWS-1, c)
        
        while q:
            r, c = q.popleft()
            seen.add((r,c))
            for dr, dc in dirs:
                addUnsurroundedIsland(r+dr, c+dc)
        
        # def surroundedDFS(r, c):
        #     if 1 <= r < ROWS-1 and 1 <= c < COLS-1 and (r, c) not in seen and board[r][c] == 'O':
        #         q.append((r,c))

        for r in range(1, ROWS-1):
            for c in range(1, COLS-1):
                if board[r][c] == 'O' and (r,c) not in seen:
                    board[r][c] = 'X'
        
        # while q:
        #     r, c = q.popleft()
        #     seen.add((r,c))
        #     board[r][c] = 'X'
        #     for dr, dc in dirs:
        #         surroundedDFS(r+dr, c+dc)
        