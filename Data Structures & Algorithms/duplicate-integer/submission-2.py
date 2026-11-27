class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        seen = set()

        for num in nums:
            if num in seen:
                return True
            
            seen.add(num)

        return False

        #time : O(n) Potentially iterate through the whole list
        #space: O(n) Potentially create a hashset with all n elements in the set