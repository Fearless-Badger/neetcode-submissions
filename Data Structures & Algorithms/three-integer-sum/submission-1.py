class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        unique_triplets = []
        nums.sort()

        for i in range(n-2):
            val = nums[i]
            
            left, right = i+1, n-1
            target = -val

            while left < right:
                cur_sum = nums[left] + nums[right]
                if cur_sum == target:
                    potential_triplet = sorted([val, nums[left], nums[right]])
                    if potential_triplet not in unique_triplets:
                        unique_triplets.append(potential_triplet)
                    left += 1
                    right -=1
                elif cur_sum > target:
                    right -= 1
                else:
                    left += 1


        return unique_triplets