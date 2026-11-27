class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        unique_triplets = []
        nums.sort()

        for i in range(n-2):
            val = nums[i]
            if val > 0:
                break

            if i > 0 and val==nums[i-1]:
                continue
            
            left, right = i+1, n-1
            target = -val

            while left < right:
                cur_sum = nums[left] + nums[right]
                if cur_sum == target:
                    #potential_triplet = sorted([val, nums[left], nums[right]])
                    #if potential_triplet not in unique_triplets:
                    unique_triplets.append([val, nums[left], nums[right]])
                    left += 1
                    right -=1
                    while nums[left] == nums[left-1] and left < right:
                        left += 1
                elif cur_sum > target:
                    right -= 1
                else:
                    left += 1


        return unique_triplets