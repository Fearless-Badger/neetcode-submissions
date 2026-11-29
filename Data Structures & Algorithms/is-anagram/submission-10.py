class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        diff = [0]*26

        for i in range(len(s)):
            diff[ ord(s[i]) - ord("a") ] += 1 # s
            diff[ ord(t[i]) - ord("a") ] -= 1 # t

        for val in diff:
            if val != 0:
                return False

        return True