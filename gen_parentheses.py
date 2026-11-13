class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        combinations = []

        def generate(open: int, closed:int, comb: list[str]):
            if len(comb) == 2*n:
                combinations.append("".join(comb))
                return

            if open < n:
                comb.append("(")
                generate(open + 1, closed, comb)
                comb.pop()

            if closed < open:
                comb.append(")")
                generate(open, closed + 1, comb)
                comb.pop()

        generate(0, 0, [])
        return combinations
        