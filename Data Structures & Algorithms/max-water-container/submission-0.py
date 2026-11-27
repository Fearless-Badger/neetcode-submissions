class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        left = 0
        right = n
        max_water = 0

        for l in range(0, n, 1):
            for r in range(l, n, 1):
                cur_height = min(heights[r], heights[l])
                cur_water = cur_height * (r - l)
                max_water = max(max_water, cur_water)

        return max_water