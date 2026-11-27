class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diff_map = {} # diff, index
        for i in range(len(nums)):
            num = nums[i]
            diff = target - num
            if diff in diff_map:
                return [ diff_map[diff], i ]
            diff_map[num] = i