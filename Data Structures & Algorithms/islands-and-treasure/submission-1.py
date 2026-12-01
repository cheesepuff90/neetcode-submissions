class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS, INF = len(grid), len(grid[0]), 2147483647
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        q = deque()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append((r, c))

        
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()

                for x, y in dirs:
                    nr, nc = r + x, c + y

                    if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == INF:
                        grid[nr][nc] = grid[r][c] + 1
                        q.append((nr, nc))

