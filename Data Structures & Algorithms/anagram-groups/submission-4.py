class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped_anagrams = defaultdict(list)

        for word in strs:
            order = [0]*26
            for char in word:
                order[ord('a') - ord(char)] += 1
            grouped_anagrams[tuple(order)].append(word)

        return list(grouped_anagrams.values())