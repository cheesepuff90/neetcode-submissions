class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        def dfs(i, j, wordIdx):
            if wordIdx == len(word):
                return True
            if i < 0 or i >= len(board) or j < 0 or j >= len(board[0]) or board[i][j] != word[wordIdx] or board[i][j] == "#":
                return False

            board[i][j] = '#'
            ans = dfs(i + 1, j, wordIdx + 1) or dfs(i, j + 1, wordIdx + 1) or dfs(i - 1, j, wordIdx + 1) or dfs(i, j - 1, wordIdx + 1)
            board[i][j] = word[wordIdx]

            return ans

        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == word[0]:
                    if dfs(i, j, 0):
                        return True
        
        return False
