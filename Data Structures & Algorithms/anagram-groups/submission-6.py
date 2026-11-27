class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped_anagrams = defaultdict(list)

        for s in strs:
            sig = [0]*26
            for char in s:
                sig[ord('a') - ord(char)] += 1

            grouped_anagrams[tuple(sig)].append(s)

        return list(grouped_anagrams.values())