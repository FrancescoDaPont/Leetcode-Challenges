class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        
        def findBound(is_first: bool) -> int:
            left, right = 0, len(nums) - 1
            bound = -1
            
            while left <= right:
                mid = left + (right - left) // 2
                
                if nums[mid] == target:
                    bound = mid
                    if is_first:
                        right = mid - 1  # Keep looking to the LEFT for the first occurrence
                    else:
                        left = mid + 1   # Keep looking to the RIGHT for the last occurrence
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
                    
            return bound

        return [findBound(True), findBound(False)]