from collections import Counter


class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        def helper(substring: str):
            c = Counter(substring)
            bad_indices = [i for i in range(len(substring)) if c[substring[i]] < k]

            if not bad_indices:
                return len(substring)

            bad_indices = [-1] + bad_indices + [len(substring)]
            max_length = 0

            for i in range(len(bad_indices) - 1):
                max_length = max(
                    max_length,
                    helper(substring[bad_indices[i] + 1 : bad_indices[i + 1]]),
                )

            return max_length

        return helper(s)


test_str = "defababbc"
test_k = 2

solver = Solution()
result = solver.longestSubstring(test_str, test_k)
