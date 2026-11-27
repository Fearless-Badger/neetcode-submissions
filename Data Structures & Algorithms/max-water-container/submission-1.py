import math

class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights) - 1
        left, right = 0, n
        max_water = 0

        while left < right:
            cur_water = (right - left) * min(heights[left], heights[right])

            max_water = max(max_water, cur_water)

            if heights[left] < heights[right]:
                left += 1
            else: # heights[left] > heights[right] 
                right -= 1

        return max_water