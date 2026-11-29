class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {} # key = freq, value = num
        freq  = [ [] for i in range(len(nums) + 1) ]

        for n in nums:
            count[n] = 1 + count.get(n, 0)
        
        for n, c in count.items():
            freq[c].append(n)

        size = 0
        res = []
        i = len(freq) - 1
        while size < k:
            while freq[i] and size < k:
                res.append( freq[i].pop() )
                size += 1
            i -= 1
        
        return res