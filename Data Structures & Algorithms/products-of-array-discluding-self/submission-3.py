class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        prefix = 1
        postfix = 1

        res = [1]*len(nums)

        for i in range(len(nums) - 1, -1, -1):
            val = postfix
            postfix *= nums[i]
            res[i] = val

        for i in range(0, len(nums), 1):
            val = prefix
            prefix *= nums[i]
            res[i] *= val

        return res