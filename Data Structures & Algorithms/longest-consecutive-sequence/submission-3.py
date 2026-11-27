class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest_subseq = 0

        lookup = set(nums)

        for num in nums:
            if num-1 not in lookup:
                cur_seq = 1
                next_num = num+1
                while next_num in lookup:
                    cur_seq  += 1
                    next_num += 1
                longest_subseq = max(longest_subseq, cur_seq)
            
                    


        return longest_subseq