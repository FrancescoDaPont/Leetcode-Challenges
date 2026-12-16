# Use BFS algo to solve this problem
from collections import deque


class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        time = 0
        rotten_queue = deque()
        visited = set()
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def find_rotten():
            rotten = []
            for r in range(len(grid)):
                for c in range(len(grid[0])):
                    if grid[r][c] == 2 and (r, c) not in visited:
                        rotten.append([r, c])
            return rotten

        first_rotten = find_rotten()
        if len(first_rotten) != 0:
            rotten_queue.append(first_rotten)
        print(rotten_queue)

        while rotten_queue:
            print("q: ", rotten_queue)
            curr = rotten_queue.popleft()
            for rotten_fruit in curr:
                r = rotten_fruit[0]
                c = rotten_fruit[1]
                # Change neighboring fresh fruits to rotten
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if (
                        0 <= nr < len(grid)
                        and 0 <= nc < len(grid[0])
                        and grid[nr][nc] == 1
                    ):
                        grid[nr][nc] = 2
                        # new_rotten.append([nr, nc])
                # Add rotten fruit to visited
                visited.add((r, c))
            new_rotten = find_rotten()
            if new_rotten:
                time += 1
                rotten_queue.append(new_rotten)

        # At the end, check if fresh oranges left in the grid
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    return -1
        return time
