class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []

        left, right = 0, k
        while right <= len(nums):
            cur_win = nums[left:right]
            res.append(max(cur_win))
            left  += 1
            right += 1

        return res