class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        closest_sum = nums[0] + nums[1] + nums[2]

        nums.sort()

        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1

            while left < right:
                curr_sum = nums[i] + nums[left] + nums[right]

                if curr_sum == target:
                    return curr_sum
                elif curr_sum < target:
                    left += 1
                else:
                    right -= 1
                if abs(target - curr_sum) < abs(target - closest_sum):
                    closest_sum = curr_sum

        return closest_sum


test_nums = [0, 3, 97, 102, 200]
test_target = 300
solver = Solution()
result = solver.threeSumClosest()

print("Result: \n", result)
