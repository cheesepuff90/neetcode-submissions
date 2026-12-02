class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            seen = set()
            for j in range(9):
                cur = board[i][j]

                if cur != ".":
                    if cur in seen:
                        return False
                    seen.add(cur)

        for i in range(9):
            seen = set()
            for j in range(9):
                cur = board[j][i]

                if cur != ".":
                    if cur in seen:
                        return False
                    seen.add(cur)

        for i in range(9):
            seen = set()
            for j in range(3):
                for k in range(3):
                    row, col = i//3*3+j, i%3*3+k

                    cur = board[row][col]
                    if cur != ".":
                        if cur in seen:
                            return False
                        seen.add(cur)
                


        return True

        