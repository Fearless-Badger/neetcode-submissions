class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False

        referee = [0] * 26

        for i in range(len(s)):
            referee[ord('a') - ord(s[i])] += 1
            referee[ord('a') - ord(t[i])] -= 1

        for num in referee:
            if num != 0:
                return False

        return True