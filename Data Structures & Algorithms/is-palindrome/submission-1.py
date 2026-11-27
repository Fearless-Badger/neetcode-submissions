class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        while l < r:
            while l < r and not self.check_al(s[l]):
                l += 1
            while r > l and not self.check_al(s[r]):
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
    
        return True


    """Returns true if a char is alphanumeric"""
    def check_al(self, c: chr) -> bool:
        val = ord(c.lower())
        if ((val <= ord('z') and val >= ord('a'))
        or (val >= ord('0') and val <= ord('9'))):
            return True
        return False