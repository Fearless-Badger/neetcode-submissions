class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        length = len(s)

        if length != len(t):
            return False

        sig = [0]*26

        for i in range(length):
            sig[ord('a') - ord(s[i])] += 1
            sig[ord('a') - ord(t[i])] -= 1

        for val in sig:
            if val:
                return False

        return True

