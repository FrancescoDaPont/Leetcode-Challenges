class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        result = []
        if not nums or len(nums) < 4:
            return result

        nums.sort()

        for a in range(len(nums) - 3):
            if a > 0 and nums[a] == nums[a - 1]:
                continue
            for b in range(a + 1, len(nums) - 2):
                if b > a + 1 and nums[b] == nums[b - 1]:
                    continue

                c = b + 1
                d = len(nums) - 1

                while c < d:
                    four_sum = nums[a] + nums[b] + nums[c] + nums[d]
                    if four_sum == target:
                        result.append([nums[a], nums[b], nums[c], nums[d]])
                        c += 1
                        d -= 1
                        while c < d and nums[c] == nums[c - 1]:
                            c += 1
                        while c < d and nums[d] == nums[d + 1]:
                            d -= 1
                    elif four_sum < target:
                        c += 1
                    else:
                        d -= 1

        return result


test_nums = [1, 0, -1, 0, -2, 2]
test_target = 0

solver = Solution()
res = solver.fourSum(test_nums, test_target)
print("RES: \n", res)
