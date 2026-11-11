class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        curr_sum = 0
        min_len = float('inf')
        
        for right in range(len(nums)):
            curr_sum += nums[right]  # Expand window to the right in O(1)
            
            # While the window satisfies the condition, shrink from the left
            while curr_sum >= target:
                min_len = min(min_len, right - left + 1)
                curr_sum -= nums[left]
                left += 1
                
        return min_len if min_len != float('inf') else 0