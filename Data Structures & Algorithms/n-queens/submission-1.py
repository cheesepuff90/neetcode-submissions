class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        ans = []
        board = [["."] * n for i in range(n)]

        def dfs(r):
            if r == n:
                copy = ["".join(row) for row in board]
                ans.append(copy)
                return
            
            for c in range(n):
                if self.isValid(r, c, board):
                    board[r][c] = "Q"
                    dfs(r + 1)
                    board[r][c] = "."
        
        dfs(0)
        return ans

    
    def isValid(self, row, col, board):
        r = row - 1

        while r >= 0:
            if board[r][col] == "Q":
                return False
            r -= 1
        
        r, c = row - 1, col - 1

        while r >= 0 and c >= 0:
            if board[r][c] == "Q":
                return False
            r -= 1
            c -= 1
    
        r, c = row - 1, col + 1

        while r >= 0 and c < len(board):
            if board[r][c] == "Q":
                return False
            r -= 1
            c += 1
        
        return True