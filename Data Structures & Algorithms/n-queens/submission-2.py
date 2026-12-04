class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # just backtrack with every possible queen placement?
        # add a queen in a location, then update the board. then move to the next row, and keep going until you find a free spot
        # if there's a row with no free spots, then backtrack. you know the current approach is not valid. when you place the queen on the last row, return the result
        # NAH - keep track of 3 sets - cols, rightDiag, leftDiag

        res = []
        queens = [-1]*n

        cols = set()
        rightDiag = set()
        leftDiag = set()

        def backtrack(row):
            if row == n:
                arr = []
                for q in queens:
                    arr.append("." * q + "Q" + "."*(n-(q+1)))
                res.append(arr)
            
            for c in range(n):
                if c not in cols and row+c not in leftDiag and row-c not in rightDiag:
                    cols.add(c)
                    leftDiag.add(row+c)
                    rightDiag.add(row-c)
                    queens[row] = c
                    backtrack(row+1)

                    queens[row] = -1
                    cols.remove(c)
                    leftDiag.remove(row+c)
                    rightDiag.remove(row-c)
        
        backtrack(0)
        return res