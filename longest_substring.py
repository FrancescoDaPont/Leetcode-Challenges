class Solution:
    def determinePrefix(self, curr_substring: str, rep_letter: str) -> str:
        prefix = ""
        rep_letter_found = False
        for c in curr_substring:

            if rep_letter_found:
                prefix += c

            if c == rep_letter:
                rep_letter_found = True

        if prefix != "":
            print("Found prefix: ", prefix)
        return prefix

    def lengthOfLongestSubstring(self, s: str) -> int:
        # Initialize, null length of longest substring, empty dict
        longest_length = 0
        current_length = 0
        dictRep = {}
        longest_string = ""
        current_string = ""

        for letter in s:
            print("current letter: ", letter)
            if (letter not in dictRep):
                dictRep[letter] = True
                current_length += 1
                current_string += letter

                if (current_length > longest_length):
                    longest_length = current_length
                    longest_string = current_string
                    print("New longest substring: ", longest_string, ". Length: ", longest_length)
            else:
                # Letter already exists, break and start over
                dictRep = {}

                prefix = self.determinePrefix(current_string, letter)
                current_string = prefix + letter
                current_length = len(current_string)

                for c in current_string:
                    dictRep[c] = True

        return longest_length

test_string = "1R1T7"

solver = Solution()
result = solver.lengthOfLongestSubstring(test_string)
print("RESULT: \n\n", result)