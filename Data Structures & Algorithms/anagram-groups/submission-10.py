class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = defaultdict(list) # key = code, value = string

        for str in strs:
            code = [0]*26
            for char in str:
                code[ ord(char) - ord("a") ] += 1
            key = tuple(code)
            ans[key].append(str)

        return list(ans.values())