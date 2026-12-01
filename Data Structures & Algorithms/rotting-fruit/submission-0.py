class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        rot = deque()
        fresh = 0
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    rot.append((r, c))
                if grid[r][c] == 1:
                    fresh += 1

        if fresh == 0:
            return 0

        time = 0
        while rot and fresh > 0:
            for _ in range(len(rot)):
                r, c = rot.popleft()

                for x, y in dirs:
                    nr, nc = r + x, c + y

                    if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == 1:
                        fresh -= 1
                        grid[nr][nc] = 2
                        rot.append((nr, nc))

            time += 1
        
        return time if fresh == 0 else -1