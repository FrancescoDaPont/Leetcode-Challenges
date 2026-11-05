class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        low = 0
        high = len(nums) - 1
        mid = 0

        while(low <= high):
            mid = low + (high - low) // 2

            if (nums[mid] == target):
                return mid
            elif (nums[mid] < target):
                low = mid + 1
            else:
                high = mid - 1

        return mid + 1 if nums[mid] < target else mid

test_nums = [1,3,5,6]
test_target = 2
solver = Solution()
result = solver.searchInsert(test_nums, test_target)
print(result)