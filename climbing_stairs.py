# This solution is O(2^n)
'''class Solution:
    def climbStairs(self, n: int) -> int:

        def climb(steps_done:int):
            if steps_done == n:
                return 1
            if steps_done > n:
                return 0

            return climb(steps_done + 1) + climb(steps_done + 2)

        return climb(0)'''

class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}

        def climb(steps_done: int) -> int:
            if steps_done == n:
                return 1
            if steps_done > n:
                return 0

            if steps_done in memo:
                return memo[steps_done]

            memo[steps_done] = climb(steps_done + 1) + climb(steps_done + 2)
            return memo[steps_done]
        
        return climb(0)