class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len = 0
        left, right = 0, 0
        prev_chars = {} # num, index

        while right < len(s):
            cur_chr = s[right]
            if cur_chr in prev_chars and prev_chars[cur_chr] >= left:
                max_len = max(max_len, right-left) # imaginary "-1" at the end of len calculation
                left = prev_chars[cur_chr] + 1
            prev_chars[cur_chr] = right
            right += 1

        max_len = max(max_len, right-left)

        return max_len