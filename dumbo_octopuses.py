class Solution:
    def parse_input(self, filename):
        with open(filename) as f:
            # Read lines, strip whitespace, and convert each character to an integer
            return [[int(char) for char in line.strip()] for line in f]

    def flash_octos(self, octo_matrix: list[list[int]]) -> int:
        nr_flashes = 0

        def modify_adj(x: int, y: int):
            nonlocal nr_flashes

            bottom_x = max(0, x - 1)
            bottom_y = max(0, y - 1)

            top_x = min(10, x + 2)
            top_y = min(10, y + 2)
            # Look for adjacent cells, update them
            for i in range(bottom_x, top_x):
                for j in range(bottom_y, top_y):
                    if octo_matrix[i][j] and octo_matrix[i][j] != 0:
                        octo_matrix[i][j] = octo_matrix[i][j] + 1

                        # Call modify_adj on modified cells in case they get to 0
                        if octo_matrix[i][j] >= 10:
                            nr_flashes += 1
                            octo_matrix[i][j] = 0
                            modify_adj(i, j)

            return

        for num in range(10000):
            print("Step ", num, ": \n")
            """for row in octo_matrix:
                print(row)"""

            for r in range(10):
                for c in range(10):
                    octo_matrix[r][c] = octo_matrix[r][c] + 1

            for r in range(10):
                for c in range(10):
                    if octo_matrix[r][c] >= 10:
                        nr_flashes += 1
                        octo_matrix[r][c] = 0
                        modify_adj(r, c)

            # Add check to see if in the current step all cells contain 0s
            all_zeros = True
            for r in range(10):
                for c in range(10):
                    if octo_matrix[r][c] != 0:
                        all_zeros = False
                        break

            if all_zeros:
                for row in octo_matrix:
                    print(row)
                return num

        return nr_flashes


solver = Solution()
grid = solver.parse_input("dumbo_octopuses_input.txt")

print(solver.flash_octos(grid))
