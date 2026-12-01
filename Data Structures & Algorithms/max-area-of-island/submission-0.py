class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        ans = 0

        def dfs(r, c):
            if grid[r][c] == 0:
                return 0
            
            grid[r][c] = 0
            cur = 1

            for x, y in dirs:
                nr, nc = r + x, c + y

                if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == 1:
                    cur += dfs(nr, nc)
            
            return cur

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    ans = max(ans, dfs(r, c))


        return ans
                