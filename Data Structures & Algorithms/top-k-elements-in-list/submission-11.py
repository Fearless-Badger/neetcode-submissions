class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = []
        count = {}
        frequency=[[] for _ in range(len(nums) + 1)]

        for num in nums:
            count[num] = count.get(num, 0) + 1

        for num, freq in count.items():
            frequency[freq].append(num)

        n = len(frequency)-1
        for i in range(n, 0, -1):
            for val in frequency[i]:
                result.append(val)
                if len(result) == k:
                    return result