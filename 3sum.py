class Solution:

    def threeSum(self, nums: list[int]) -> list[list[int]]:
        sorted_list = sorted(nums)
        solution = []
        n = len(sorted_list)

        for i in range(n - 2):
            # Skip duplicate values for the first element
            if i > 0 and sorted_list[i] == sorted_list[i - 1]:
                continue

            left_p = i + 1
            right_p = n - 1

            while left_p < right_p:
                total = (
                    sorted_list[i] + sorted_list[left_p] + sorted_list[right_p]
                )

                if total == 0:
                    solution.append(
                        [sorted_list[i], sorted_list[left_p], sorted_list[right_p]]
                    )

                    # Skip duplicate values for left_p and right_p
                    while (
                        left_p < right_p
                        and sorted_list[left_p] == sorted_list[left_p + 1]
                    ):
                        left_p += 1
                    while (
                        left_p < right_p
                        and sorted_list[right_p] == sorted_list[right_p - 1]
                    ):
                        right_p -= 1

                    left_p += 1
                    right_p -= 1

                elif total < 0:
                    left_p += 1
                else:
                    right_p -= 1

        return solution
    
test = [0,0,0,0]

solver = Solution()
result = solver.threeSum(test)
print("RESULT: \n\n", result)