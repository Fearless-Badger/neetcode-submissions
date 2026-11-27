class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 1 <= len(nums) <= 10^4
        # -1000 <= nums[i] <= 1000
        # 1 <= k <= num of distinct elements in nums

        # count { num : freq }
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        n = len(nums)
        freq = [ [] for i in range(0, n+1, 1) ]

        for num, frq in count.items():
            freq[frq].append(num)

        top_k_elements = []

        for i in range(len(freq)-1, 0, -1):
            if freq[i]:
                for num in freq[i]:
                    top_k_elements.append(num)
                    if len(top_k_elements) == k:
                        return top_k_elements

        
