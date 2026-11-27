class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = postfix = 1
        res = [1]*len(nums)
        pre = 0
        pos = len(nums) - 1
        while pre < len(nums):

            res[pre] *= prefix
            res[pos] *= postfix

            prefix *= nums[pre]
            postfix *= nums[pos]

            pre += 1
            pos -= 1

        return res

        # for i in range(len(nums) - 1, -1, -1):
        #     res[i] *= postfix
        #     postfix *= nums[i]

        # for i in range(0, len(nums), 1):
        #     res[i] *= prefix
        #     prefix *= nums[i]
            