class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # 3 <= len(nums) <= 1000
        # -10^5 <= nums[i] <= 10^5

        result = []
        n = len(nums)-1
        nums.sort()

        for i, num in enumerate(nums):
            if i > 0 and num == nums[i-1]:
                continue

            l, r = i+1, n

            while l < r:
                cur_sum = num + nums[l] + nums[r]
                if cur_sum > 0:
                    r-=1
                elif cur_sum < 0:
                    l += 1
                else: #cur_sum == 0
                    if [num, nums[l], nums[r]] not in result:

                        result.append([num, nums[l], nums[r]])
                        l += 1
                        r -=1
                        while nums[l] == nums[l-1] and l < r:
                            l += 1

        return result