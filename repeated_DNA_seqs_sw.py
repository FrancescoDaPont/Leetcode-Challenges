class Solution:
    def findRepeatedDnaSequences(self, s: str) -> list[str]:
        if len(s) < 10:
            return []

        seen = set()
        repeated = set()

        for i in range(len(s) - 9):
            curr_string = s[i:i+10]

            if curr_string in seen:
                repeated.add(curr_string)
            else:
                seen.add(curr_string)

        return list(repeated)