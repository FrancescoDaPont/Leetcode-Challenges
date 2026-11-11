class Solution:
    def findMin(self, nums: list[int]) -> int:
        low = 0
        high = len(nums) - 1

        while low < high:
            mid = low + (high - low) // 2

            if nums[mid] > nums[high]:
                low = mid + 1
            else:
                high = mid

        return nums[low]

test_nums = [3,4,5,1,2]

solver = Solution()
result = solver.findMin(test_nums)
print("Result: \n\n", result)