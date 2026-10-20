class Solution:
    def maxArea(self, height: list[int]) -> int:
        current_biggest_area = 0
        leftP = 0
        rightP = len(height) - 1

        while (leftP != rightP):
            distance = rightP - leftP
            max_height = min(height[leftP], height[rightP])
            current_biggest_area = max(current_biggest_area, max_height*distance)

            if (height[leftP] <= height[rightP]):
                leftP += 1
            else:
                rightP -= 1

        return current_biggest_area
    
test = [1,8,6,2,5,4,8,3,7]

solver = Solution()
result = solver.maxArea(test)
print("RESULT: \n\n", result)