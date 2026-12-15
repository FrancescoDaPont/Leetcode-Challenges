"""
# First solution, probably correct, but too slow for really big nums, e.g:
# dividend = -2147483648 divisor = -1
class Solution:
def divide(self, dividend: int, divisor: int) -> int:
    quotient = 0
    sum = divisor
    step = 1

    if (dividend < 0 and divisor > 0) or (dividend > 0 and divisor < 0):
        step = -1

    while abs(sum) <= abs(dividend):
        print(sum)
        sum += divisor
        quotient += step

    return quotient
"""


class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        quotient = 0
        divisor_negative = divisor < 0 and dividend > 0 or divisor > 0 and dividend < 0

        while abs(dividend) >= abs(divisor):
            exp = 0
            subtrahend = divisor
            new_subtrahend = divisor
            while abs(new_subtrahend) <= abs(dividend):
                subtrahend = new_subtrahend
                exp += 1
                new_subtrahend = divisor << exp
                print(subtrahend)

            dividend = (
                dividend - subtrahend if not divisor_negative else dividend + subtrahend
            )
            print("current dividend: ", dividend)
            print("exp: ", exp)
            quotient += 1 << exp - 1
            print(quotient)

        return (
            min(quotient, 2147483647)
            if not divisor_negative
            else max(-quotient, -2147483648)
        )


solver = Solution()
result = solver.divide(2147483647, 1)

print("RESULT: ", result)
