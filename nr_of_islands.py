class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        cols = len(grid[0])
        rows = len(grid)
        nr_islands = 0
        helper = [["O" for j in range(cols)] for i in range(rows)]
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def explore_neighbors(r: int, c: int):
            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and helper[nr][nc] != "X"
                    and grid[nr][nc] == "1"
                ):
                    helper[nr][nc] = "X"
                    explore_neighbors(nr, nc)

        for r in range(rows):
            for c in range(cols):
                if helper[r][c] != "X" and grid[r][c] == "1":
                    helper[r][c] = "X"
                    nr_islands += 1
                    explore_neighbors(r, c)

        return nr_islands
