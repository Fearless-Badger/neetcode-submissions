class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        result = []
        n = len(numbers)

        left, right = n-2, n-1
        while True:
            if numbers[left] + numbers[right] == target:
                return [left + 1, right + 1]
            elif (left - 1) >= 0:
                left -= 1
            elif(left - 1) <= 0:
                right -= 1
                left = right - 1