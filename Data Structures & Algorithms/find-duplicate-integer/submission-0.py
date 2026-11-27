class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        scan = lag = nums[0]

        for idx, val in enumerate(nums):
            if idx==0:
                continue

            lag = idx - 1

            while lag >= 0:
                if nums[lag] == val:
                    return val
                lag -= 1