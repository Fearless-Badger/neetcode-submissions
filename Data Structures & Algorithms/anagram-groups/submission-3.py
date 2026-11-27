class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for s in strs:
            order = [0]*26

            for char in s:
                order[ord('a') - ord(char)] += 1

            res[tuple(order)].append(s)

        return [list(val) for val in res.values() ]
            