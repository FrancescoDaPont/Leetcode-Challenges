"""
Part A1: Version Compare (≈ 20 min)
Module versions look like 17.0.1.2: numbers separated by dots, with any number of parts.

Write compare_versions(a, b). It returns -1 if a is older,
1 if a is newer and 0 if they're equal. Missing parts count as 0.

a  b                Result
17.0.1.2 17.0.1.10  -1
1.0  1               0
2.1  2.0.9           1
1.01 1.1             0

Just in theory:
Pre-release suffixes: 1.2.0-beta < 1.2.0 (a release is newer than its pre-release),
and -alpha < -beta < -rc1. Reference: compare_versions_v2.

"""


class Solution:
    def compare_versions(self, a: str, b: str):
        a_nums = a.split(".")
        b_nums = b.split(".")

        for i in range(max(len(a_nums), len(b_nums))):
            ver_a = 0
            ver_b = 0
            if i < len(a_nums):
                ver_a = int(a_nums[i])
            if i < len(b_nums):
                ver_b = int(b_nums[i])

            if ver_a > ver_b:
                return 1
            elif ver_a < ver_b:
                return -1

        return 0


test_a = "1.01"
test_b = "1.1"
solver = Solution()
result = solver.compare_versions(test_a, test_b)

print(result)
