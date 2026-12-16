class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        if not heights or not heights[0]:
            return []

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        rows = len(heights)
        cols = len(heights[0])

        pacific = {}
        atlantic = {}

        for r in range(rows):
            for c in range(cols):
                if (r == 0 or c == 0) and (r, c) not in pacific:
                    pacific[(r, c)] = []
                if (r == rows - 1 or c == cols - 1) and (r, c) not in atlantic:
                    atlantic[(r, c)] = []

        # print("pacific: ", pacific)
        # print("atlantic: ", atlantic)

        touched_by_pacific = set()
        touched_by_atlantic = set()

        def visit_adj(visited: set, cell: tuple, touched_by: set):
            visited.add(cell)
            touched_by.add(cell)
            r = cell[0]
            c = cell[1]

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and heights[nr][nc] >= heights[r][c]
                    and (nr, nc) not in visited
                ):
                    visited.add((nr, nc))
                    visit_adj(visited, (nr, nc), touched_by)

            return

        for p in pacific:
            visited = set()
            visit_adj(visited, p, touched_by_pacific)

        for a in atlantic:
            visited = set()
            visit_adj(visited, a, touched_by_atlantic)

        access_both_oceans = touched_by_pacific.intersection(touched_by_atlantic)
        return list(access_both_oceans)
