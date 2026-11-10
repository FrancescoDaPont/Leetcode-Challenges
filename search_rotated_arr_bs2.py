class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        if not nums:
            return False

        low = 0
        high = len(nums) - 1

        while low < high:
            mid = low + (high - low) // 2

            if nums[mid] > nums[high]:
                low = mid + 1
            # Not possible to discern whether to go right or left to find the pivot,
            # in this case, search whole list to find the correct value
            elif nums[mid] == nums[high] == nums[low]:
                return any(num == target for num in nums)
            else:
                high = mid

        pivot = low
        print("Pivot is ", nums[pivot], "in position ", pivot)
        low = 0
        high = len(nums) - 1
        
        if pivot > 0 and target >= nums[pivot] and target <= nums[high]:
            # Target lies in the right sorted half
            low = pivot
        else:
            # Target lies in the left sorted half (or array is not rotated)
            high = pivot - 1 if pivot > 0 else len(nums) - 1
        while low <= high:
            mid = low + (high - low) // 2

            if nums[mid] == target:
                return True
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        
        return False

test_nums = [5,1,3]
test_target = 3

solver = Solution()
result = solver.search(test_nums, test_target)

print("RESULT: \n\n", result)