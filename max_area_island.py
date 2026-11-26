class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        max_area = 0

        if not grid or not grid[0]:
            return max_area

        rows = len(grid)
        cols = len(grid[0])
        visited = [[False for _ in range(cols)] for _ in range(rows)]
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def explore_neighbors(row: int, col: int, area: int):
            for dr, dc in directions:
                nr, nc = row + dr, col + dc

                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and not visited[nr][nc]
                    and grid[nr][nc] == 1
                ):
                    visited[nr][nc] = True
                    area = explore_neighbors(nr, nc, area + 1)

            return area

        for r in range(rows):
            for c in range(cols):
                if not (visited[r][c]) and grid[r][c] == 1:
                    visited[r][c] = True
                    max_area = max(max_area, explore_neighbors(r, c, 1))

        return max_area
