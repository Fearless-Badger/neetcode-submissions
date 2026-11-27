class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        order = [0]*26

        for i in range(len(s)):
            order[ord('a') - ord(s[i])] += 1
            order[ord('a') - ord(t[i])] -= 1

        for val in order:
            if val != 0:
                return False

        return True