class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = []
        count = {}
        frequency=[[] for _ in nums]

        for num in nums:
            count[num] = count.get(num, 0) + 1

        for num, freq in count.items():
            frequency[freq-1].append(num)

        n = len(frequency)
        for i in range(n, 0, -1):
            for val in frequency[i-1]:
                result.append(val)
                if len(result) == k:
                    return result