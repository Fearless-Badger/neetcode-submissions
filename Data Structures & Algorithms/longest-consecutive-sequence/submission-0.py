class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        result = 0
        seen = {}

        for i, num in enumerate(nums):
            seen[num] = i

        for num, idx in seen.items():

            cur_length = 1
            cur_val    = num

            if (cur_val-1) not in seen:
                while (cur_val+1 in seen):
                    cur_length += 1
                    cur_val += 1

            result = max(result, cur_length)


        return result