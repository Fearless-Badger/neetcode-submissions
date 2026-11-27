class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        n = len(nums)
        output = [1]*n

        prefix = 1
        for i in range(0, n, 1):
            val = nums[i]
            output[i] *= prefix
            prefix *= val

        postfix = 1
        for i in range(n-1, -1, -1):
            val = nums[i]
            output[i] *= postfix
            postfix *= val

        return output