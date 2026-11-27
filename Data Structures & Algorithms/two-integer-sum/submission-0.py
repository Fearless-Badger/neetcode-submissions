class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        previous = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in previous:
                return [previous[diff], i] #guaranteed solution
            previous[n] = i

        #time:   O(n) Iterate through the array once
        #memory: O(n) Potentially have to add every value to the hashmap, so memory theoretically grows with input