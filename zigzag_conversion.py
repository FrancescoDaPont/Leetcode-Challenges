class Solution:
    def convert(self, s: str, numRows: int) -> str:
        zigzag_string = ""
        pace_first_last = 2 * numRows - 2

        if(numRows == 1):
            return s

        for curr_row in range(numRows):
            prev_pos = curr_row
            if(prev_pos < len(s)):
                zigzag_string += s[prev_pos]
            first_or_last_row = (curr_row == 0 or curr_row == numRows - 1)

            print(first_or_last_row)

            while (first_or_last_row and prev_pos < len(s) and pace_first_last > 0 and (prev_pos + pace_first_last < len(s))):
                zigzag_string += s[prev_pos + pace_first_last]
                prev_pos = prev_pos + pace_first_last
                print("row: ", curr_row, "zigzagstring: ", zigzag_string)

            pace_middle = 2 * numRows - 2 * (curr_row) - 2
            pace_comeback = 2 * curr_row
            comeback_flag = False
            while (not first_or_last_row and prev_pos < len(s) and pace_middle > 0 and ((not comeback_flag and (prev_pos + pace_middle < len(s))) or (comeback_flag and (prev_pos + pace_comeback < len(s))))):
                if (not comeback_flag):
                    zigzag_string += s[prev_pos + pace_middle]
                    prev_pos = prev_pos + pace_middle
                else:
                    zigzag_string += s[prev_pos + pace_comeback]
                    prev_pos = prev_pos + pace_comeback
                
                print("row: ", curr_row, "zigzagstring: ", zigzag_string)
                comeback_flag = not comeback_flag

        return zigzag_string

test = "A"

solver = Solution()
result = solver.convert(test, 2)

print("RESULT: \n\n", result)