"""
A warehouse records the stock moves for one product, in order:

IN 10 @ 5.00
IN 5 @ 6.00
OUT 12
IN 10 @ 4.00
OUT 8

IN q @ c receives q units that cost c each.
OUT q ships q units.
The company values stock using FIFO (first in, first out): units leave in the order they
arrived, at the cost they arrived with.

Write fifo(moves). It returns two values:
-	cost of goods sold: the total cost of everything shipped
-	remaining stock value: the cost of everything still in the warehouse
Moves   Result
the example above (100.00, 20.00)
IN 3 @ 2.50, OUT 3 (7.50, 0.00)
(no moves)  (0.00, 0.00)
If a move ships more units than are in stock, or a line can't be read, report an error
that says which line caused it.

"""

from collections import deque


class Solution:
    def fifo(self, moves: str):
        goods: float = 0
        warehouse: float = 0
        avg_cost: float = 0

        warehouse_queue = deque()

        moves = moves.splitlines()

        for m in moves:
            move = m.split(" ")
            if move[0] == "IN":
                qty = int(move[1])
                price = float(move[3])

                for _ in range(qty):
                    warehouse_queue.append(price)

            else:
                qty = int(move[1])
                if len(warehouse_queue) < qty:
                    error_text = "ERROR at line: " + m
                    return error_text

                for _ in range(qty):
                    out_good: float = warehouse_queue.popleft()
                    # goods += out_good # Previous solution
                    goods += avg_cost

            total: float = 0
            for val in warehouse_queue:
                total += val
            print("average cost: ", avg_cost, " at command: ", m)
            avg_cost = total / len(warehouse_queue)

        # while warehouse_queue: # Previous solution
        for _ in range(len(warehouse_queue)):
            warehouse += avg_cost

        return goods, warehouse


solver = Solution()
result = solver.fifo("""IN 10 @ 5.00
IN 5 @ 6.00
OUT 12
IN 10 @ 4.00
OUT 8""")

print("RESULT: \n", result)
