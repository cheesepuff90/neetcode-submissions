class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowDict = defaultdict(list)
        colDict = defaultdict(list)
        sqDict = defaultdict(list)
        
        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue

                cur = board[r][c]

                if cur in rowDict[r] or cur in colDict[c] or cur in sqDict[(r//3, c//3)]:
                    return False
                
                rowDict[r].append(cur)
                colDict[c].append(cur)
                sqDict[(r//3, c//3)].append(cur)

        return True