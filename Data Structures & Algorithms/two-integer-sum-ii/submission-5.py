class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # 2 <= len(numbers) <= 1000
        # -1000 <= numbers[i] <= 1000
        # -1000 <= target <= 1000

        n = len(numbers)
        left, right = 0, n-1

        while left < right:
            cur_sum = numbers[left] + numbers[right]

            if cur_sum < target:
                left += 1
            elif cur_sum > target:
                right -= 1
            else:
                return [left+1, right+1]

        


        
        # return the INDICIES of numbers