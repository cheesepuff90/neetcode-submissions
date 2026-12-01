class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROW, COL = len(heights), len(heights[0])
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        pac = [[False] * COL for _ in range(ROW)]
        atl = [[False] * COL for _ in range(ROW)]

        def bfs(start, ocean):
            q = deque(start)

            while q:
                r, c = q.popleft()
                ocean[r][c] = True
                for x, y in dirs:
                    nr, nc = r + x, c + y

                    if 0 <= nr < ROW and 0 <= nc < COL and not ocean[nr][nc] and heights[nr][nc] >= heights[r][c]:
                        q.append((nr, nc))


        pacific, atlantic = [], []

        for r in range(ROW):
            pacific.append((r, 0))
            atlantic.append((r, COL-1))

        for c in range(COL):
            pacific.append((0, c))
            atlantic.append((ROW-1, c))

        bfs(pacific, pac)
        bfs(atlantic, atl)

        ans = []
        for r in range(ROW):
            for c in range(COL):
                if pac[r][c] and atl[r][c]:
                    ans.append([r, c])
        
        return ans

        