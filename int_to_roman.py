class Solution:
    def intToRoman(self, num: int) -> str:
        ave_caesar = ""
        thousands = num // 1000
        ave_caesar += "M"*thousands

        num -= thousands*1000

        hundreds = num // 100
        if (hundreds == 4):
            sign = "CD"
        elif (hundreds == 9):
            sign = "CM"
        elif (5 <= hundreds < 9):
            sign = "D" + "C"*(hundreds - 5)
        elif (0 <= hundreds < 4):
            sign = "C"*(hundreds)

        ave_caesar += sign
        num -= hundreds*100

        tens = num // 10
        if (tens == 4):
            sign = "XL"
        elif (tens == 9):
            sign = "XC"
        elif (5 <= tens < 9):
            sign = "L" + "X"*(tens - 5)
        elif (0 <= tens < 4):
            sign = "X"*(tens)

        ave_caesar += sign
        num -= tens*10

        units = num
        if (units == 4):
            sign = "IV"
        elif (units == 9):
            sign = "IX"
        elif (5 <= units < 9):
            sign = "V" + "I"*(units - 5)
        elif (0 <= units < 4):
            sign = "I"*(units)

        ave_caesar += sign
        num -= units

        return ave_caesar

test = 3749

solver = Solution()
result = solver.intToRoman(test)
print("RESULT: \n\n", result)