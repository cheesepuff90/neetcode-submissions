class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS, INF = len(grid), len(grid[0]), 2147483647
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def bfs(r, c):
            q = deque()
            q.append((r, c))

            visited = [[False] * COLS for _ in range(ROWS)]

            step = 0

            while q:
                for _ in range(len(q)):
                    r, c = q.popleft()

                    if visited[r][c]:
                        continue
                    
                    visited[r][c] = True

                    if grid[r][c] == 0:
                        return step

                    for x, y in dirs:
                        nr, nc = r + x, c + y

                        if nr < 0 or nc < 0 or nr >= ROWS or nc >= COLS or grid[nr][c] == -1:
                            continue
                        
                        q.append((nr, nc))
                
                step += 1

            return step

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == INF:
                    grid[r][c] = bfs(r, c)