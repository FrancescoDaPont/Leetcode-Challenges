class Solution:

  def search(self, nums: list[int], target: int) -> int:
    if not nums:
      return -1

    # Step 1: Find the index of the minimum element (the rotation pivot)
    low = 0
    high = len(nums) - 1

    # Che dire, col min funziona...
    while low < high:
      mid = low + (high - low) // 2
      # If the mid element is greater than the high element, 
      # the minimum must be to the right.
      if nums[mid] > nums[high]:
        low = mid + 1
      else:
        # Otherwise, the minimum is at mid or to the left.
        high = mid

    # 'low' (or 'high') now points to the index of the minimum element
    min_index = low

    # Step 2: Determine which sorted subarray to search based on the minimum index
    low = 0
    high = len(nums) - 1

    if min_index > 0 and target >= nums[min_index] and target <= nums[high]:
      # Target lies in the right sorted half
      low = min_index
    else:
      # Target lies in the left sorted half (or array is not rotated)
      high = min_index - 1 if min_index > 0 else len(nums) - 1

    # Step 3: Do standard binary search on the chosen subarray
    while low <= high:
      mid = low + (high - low) // 2

      if nums[mid] == target:
        return mid
      elif nums[mid] < target:
        low = mid + 1
      else:
        high = mid - 1

    return -1

test_nums = [8,9,2,3,4]
test_target = 9

solver = Solution()
result = solver.search(test_nums, test_target)

print("Result:\n\n", result)