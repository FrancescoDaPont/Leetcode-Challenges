class Solution:
    def reverse(self, x: int) -> int:
        reversed_value = 0

        value = str(x)
        length_str = len(value)

        reversed = ""

        # Take negative values into account
        if(value[0] == "-"):
           reversed += "-"

        ending_zeros = True
        for c in range(length_str - 1, -1, -1):
            if (value[c] != 0):
                ending_zeros = False
            if (value[c] != "-" and (value[c] != 0 or (value[c] == 0 and not ending_zeros))):
                reversed += value[c]
                print("Reversed number: ", reversed)

        reversed_value = int(reversed)
        print("reversed value: ", reversed_value)

        # If out of bounds, return 0
        if (reversed_value > (2147483648 - 1) or reversed_value < - 2147483648):
           return 0
       
        return reversed_value


test = 120

solver = Solution()
result = solver.reverse(test)
print("RESULT: \n\n", result)