class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {} # num, freq

        for i, num in enumerate(nums):
            map[num] = map.get(num, 0) + 1

        top_freq = list(sorted(map.items(), key= lambda item: item[1], reverse=True))

        values = []
        for i in range(len(top_freq)):
            values.append(top_freq[i][0])
            if i == k-1:
                return values