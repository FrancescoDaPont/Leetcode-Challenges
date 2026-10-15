class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l_point = 0
        r_point= 0
        dict_rep = {}
        max_length = 0
        curr_length = 0

        for letter in s:
            if letter not in dict_rep:
                dict_rep[letter] = 1
            else:
                dict_rep[letter] += 1

            while (dict_rep[letter] > 1):
                letter_left_pointer = s[l_point]
                dict_rep[letter_left_pointer] -= 1
                l_point += 1

            curr_length = r_point - l_point + 1
            if (curr_length > max_length):
                max_length = curr_length
            r_point += 1

        return max_length

test_string = "abcabcbb"

solver = Solution()
result = solver.lengthOfLongestSubstring(test_string)
print("RESULT: \n\n", result)