class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        max_len = 0
        chr_set = {} # char : count
        left = 0
        freq = 0
        for right in range(len(s)):
            chr_set[s[right]] = chr_set.get(s[right], 0) + 1
            freq = max(freq, chr_set[s[right]])

            # window violation
            while (right - left + 1) - freq > k:
                chr_set[s[left]] -= 1
                left += 1

            max_len = max(max_len, (right - left + 1))

        return max_len