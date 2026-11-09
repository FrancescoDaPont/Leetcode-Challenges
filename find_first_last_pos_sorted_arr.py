class Solution:
    def binSearchWithRange(self, range: list[int], nums: list[int], target: int,
                            left:int, right:int, search_left:bool, search_right:bool):

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == target:
                # Update range
                if(range[0] >= mid or range[0] == -1):
                    range[0] = mid
                if(range[1] <= mid or range[1] == -1):
                    range[1] = mid

                if len(nums) == 1:
                    return
                # Call function if target is found on the right and left
                if(search_left and mid > 0 and nums[mid - 1] == target):
                    self.binSearchWithRange(range, nums, target, left, mid - 1, True, False)
                if(search_right and mid < len(nums) - 1 and nums[mid + 1] == target):
                    self.binSearchWithRange(range, nums, target, mid + 1, right, False, True)
                break

            elif(nums[mid] < target):
                left = mid + 1
            else:
                right = mid - 1
        return
    
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        if not nums:
            return [-1, -1]
        range = [-1, -1]
        left = 0
        right = len(nums) - 1

        self.binSearchWithRange(range, nums, target, left, right, True, True)

        return range

# This solution is technically O(N)
# Better to do solve it with 2 modified binary searches which continue to look left
# or right, based on a flag, in case they hit the target they continue looking
# in the current direction

test_nums = [2, 2]
test_target = 8

solver = Solution()
result = solver.searchRange(test_nums, test_target)

print("Result: \n\n", result)