class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        min_len = 0
        curr_len = 0
        curr_sum = nums[0]

        left = 0
        right = 0

        while right < len(nums):
            curr_len = right - left + 1

            if (curr_sum >= target):
                min_len = curr_len if min_len == 0 else min(min_len, curr_len)
                curr_sum -= nums[left]
                left += 1
            else:
                right += 1
                if right <= len(nums) - 1:
                    curr_sum += nums[right]
                if min_len != 0:
                    if left <= len(nums) - 1:
                        curr_sum -= nums[left]
                    left += 1

        return min_len

test_target = 7
test_nums = [2,3,1,2,4,3]

solver = Solution()
result = solver.minSubArrayLen(test_target, test_nums)

print(result)