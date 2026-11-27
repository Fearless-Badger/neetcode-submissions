class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = defaultdict(list)

        for string in strs:

            count = [0]*26

            for char in string:
                count[ord(char) - ord('a')] += 1
            
            res[tuple(count)].append(string)

        return res.values()

#Time: O(m*n) since two loops are used
#Memory: O(m)
# m = number of strings
# n = length of the longest string
