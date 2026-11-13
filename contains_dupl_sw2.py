class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        if not nums:
            return False

        occurr_dict = {}

        for i in range(len(nums)):
            curr_num = nums[i]
            if curr_num not in occurr_dict:
                occurr_dict[curr_num] = i
            else:
                if i - occurr_dict[curr_num] <= k:
                    return True
                else:
                    occurr_dict[curr_num] = i

        return False

solver = Solution()
print(solver.containsNearbyDuplicate([1,2,3,1,2,3], 2))