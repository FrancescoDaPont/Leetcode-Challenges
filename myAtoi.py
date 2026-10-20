class Solution:
    def myAtoi(self, s: str) -> int:
        number_read = 0
        MAX = 2147483647
        MIN = -2147483648
        VALID_CHARS = {"0":0, "1":1, "2":2, "3":3, "4":4, "5":5, "6":6, "7":7, "8":8, "9":9}

        while(s and s[0] == " "):
            s = s[1:]

        if(not s):
            return number_read
        
        negative = False
        if(s[0] == "-"):
            negative = True
            s = s[1:]
        elif(s[0] == "+"):
            s = s[1:]

        # or: s.lstrip("0")
        while(s and s[0] == "0"):
            s = s[1:]

        if(not s):
            return 0

        for j in range(len(s)):
            if(s[j] not in VALID_CHARS.keys()):
                s = s[:j]
                break

        power = 0
        for i in range(len(s) - 1, -1, -1):
            number_read += VALID_CHARS[s[i]]*10**power
            power += 1

        if (negative):
            number_read *= -1

        if (not negative and number_read > MAX):
            return MAX

        if (negative and number_read < MIN):
            return MIN

        return number_read

test = " "

solver = Solution()
result = solver.myAtoi(test)
print("RESULT: \n\n", result)