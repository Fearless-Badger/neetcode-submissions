class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        buckets = defaultdict(list) # signature, string

        for s in strs:
            map = [0] * 26
            for c in s:
                map[ord(c) - ord("a")] += 1
            
            buckets[tuple(map)].append(s)

        return list(buckets.values())
