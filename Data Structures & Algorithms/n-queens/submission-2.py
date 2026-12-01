class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [['.'] * n for _ in range(n)]
        ans = []

        def dfs(row):
            if row == n:
                copy = [''.join(r) for r in board]
                ans.append(copy)
                return
            
            for col in range(n):
                if self.valid(board, row, col):
                    board[row][col] = 'Q'
                    dfs(row + 1)
                    board[row][col] = '.'

        
        dfs(0)
        return ans
    
    def valid(self, board, r, c):
        row = r - 1

        while row >= 0:
            if board[row][c] == 'Q':
                return False
            row -= 1
        
        row, col = r - 1, c - 1

        while row >= 0 and col >= 0:
            if board[row][col] == 'Q':
                return False
            row -= 1
            col -= 1
        
        row, col = r - 1, c + 1

        while row >= 0 and col < len(board):
            if board[row][col] == 'Q':
                return False
            row -= 1
            col += 1
        
        return True