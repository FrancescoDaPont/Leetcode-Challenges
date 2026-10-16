import math

# Solution is O(n^2) but still good, can be reduced to O(n) by using Manacher's Algo
class Solution:
    def longestPalindrome(self, s: str) -> str:
        longest_pal = ""

        for pivot_pos in range(len(s)):

            l_point = pivot_pos - 1
            r_point = pivot_pos + 1
            current_substring = s[pivot_pos]
            if (len(current_substring) > len(longest_pal)):
                longest_pal = current_substring

            while (l_point >= 0 and r_point < len(s) and s[l_point] == s[r_point]):
                current_substring = s[l_point] + current_substring + s[r_point]
                print(current_substring)
                if (len(current_substring) > len(longest_pal)):
                    longest_pal = current_substring

                l_point -= 1
                r_point += 1

            current_substring = ""
            l_point = pivot_pos
            r_point = pivot_pos + 1

            while (l_point >= 0 and r_point < len(s) and s[l_point] == s[r_point]):
                current_substring = s[l_point] + current_substring + s[r_point]

                if (len(current_substring) > len(longest_pal)):
                    longest_pal = current_substring

                l_point -= 1
                r_point += 1

        print("longest_pal: ", longest_pal)
        return longest_pal

test_string = "cddp"

solver = Solution()
result = solver.longestPalindrome(test_string)
print("RESULT: \n\n", result)