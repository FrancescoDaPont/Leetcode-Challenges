OPENING = {")": "(", "]": "[", "}": "{", ">": "<"}
CLOSING = {")": 3, "]": 57, "}": 1197, ">": 25137}
IN_SCOR = {"(": 1, "[": 2, "{": 3, "<": 4}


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

    def syntax_scoring_p2(self):
        with open("syntax_scoring_input.txt") as f:
            line_scores = []

            for line in f:
                line = line.strip()
                # print(line)
                line_st = []
                corrupted = False

                for character in line:
                    if character in CLOSING:
                        if not line_st[-1] or line_st[-1] != OPENING[character]:
                            # Break as we are not considering wrong lines
                            corrupted = True
                            break
                        else:
                            # Still pop all open chars if they
                            # correspond to the closing one to
                            # update the stack
                            line_st.pop()

                    else:
                        line_st.append(character)

                # Incomplete line
                if not corrupted and line_st:
                    line_score = 0

                    while line_st:
                        c = line_st.pop()
                        line_score = line_score * 5 + IN_SCOR[c]

                    line_scores.append(line_score)

            # No more lines, take middle score from sorted list
            line_scores.sort()

        return line_scores[len(line_scores) // 2]


solver = Solution()
print("PART1: ", solver.syntax_scoring())
print("PART2: ", solver.syntax_scoring_p2())
