OPENING = {")": "(", "]": "[", "}": "{", ">": "<"}
CLOSING = {")": 3, "]": 57, "}": 1197, ">": 25137}


class Solution:
    def syntax_scoring(self):
        error_score = 0
        with open("syntax_scoring_input.txt") as f:
            for line in f:
                # print(line)
                line_st = []

                for character in line:
                    if character in CLOSING:
                        if not line_st[-1] or line_st[-1] != OPENING[character]:
                            error_score += CLOSING[character]
                            break
                        else:
                            line_st.pop()

                    else:
                        line_st.append(character)

        return error_score


solver = Solution()
print(solver.syntax_scoring())
