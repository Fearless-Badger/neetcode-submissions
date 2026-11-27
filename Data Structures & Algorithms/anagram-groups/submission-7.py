from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        buckets = {} # signature, string

        for str in strs:
            map = [0] * 26
            for i in range (len(str)):
                map[ord(str[i]) - ord("a")] += 1
            
            buckets.setdefault(tuple(map), []).append(str)

        ans = []
        for key, value in buckets.items():
            ans.append(value)

        return ans