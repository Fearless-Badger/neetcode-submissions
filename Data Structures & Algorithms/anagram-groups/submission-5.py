from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagrams = defaultdict(list) # sig : word

        for word in strs:
            cur_sig = [0]*26
            for char in word:
                cur_sig[ord('a') - ord(char)] += 1

            anagrams[tuple(cur_sig)].append(word)

        res = []
        for _, words in anagrams.items():
            res.append(words)
        return res



