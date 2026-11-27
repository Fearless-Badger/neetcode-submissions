class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # 2 <= len(nums) <= 1000
        # -10,000,000 <= nums[i] <= 10,000,000
        # -10,000,000 <= target  <= 10,000,000

        seen = {}

        for idx, num in enumerate(nums):

            diff = target - num

            if diff in seen:
                return [seen[diff], idx]
            else:
                seen[num] = idx