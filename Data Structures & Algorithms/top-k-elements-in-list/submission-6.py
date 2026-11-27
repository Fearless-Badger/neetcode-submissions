class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = []

        freq = [[] for i in range(len(nums) + 1 )]
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1

        for num, cnt in count.items():
            freq[cnt].append(num)

        for i in range(len(freq)-1, 0, -1):
            for elem in freq[i]:
                result.append(elem)
                if len(result) == k:
                    return result

        return result