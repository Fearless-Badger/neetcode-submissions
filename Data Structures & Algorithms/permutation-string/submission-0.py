class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        #
        # Input: s1 = "abc", s2 = "lecabee"
        #
        # Output: true
        #

        if len(s1) > len(s2):
            return False

        s1Count, s2Count = [0]*26, [0]*26

        for i in range(len(s1)):
            s1Count[ord(s1[i]) - ord('a')] += 1
            s2Count[ord(s2[i]) - ord('a')] += 1

        matches = 0
        for i in range(26):
            matches += 1 if s1Count[i]==s2Count[i] else 0

        l = 0
        for r in range(len(s1), len(s2)):
            if matches==26:
                return True

            cur_key = ord(s2[r]) - ord('a')
            s2Count[cur_key] += 1

            if s1Count[cur_key] == s2Count[cur_key]:
                matches += 1
            elif s1Count[cur_key] + 1 == s2Count[cur_key]:
                matches -= 1

            prev_key = ord(s2[l]) - ord('a')
            s2Count[prev_key] -= 1

            if s2Count[prev_key] == s1Count[prev_key]:
                matches += 1
            elif s1Count[prev_key] - 1 == s2Count[prev_key]:
                matches -= 1

            l += 1
            

        return matches==26