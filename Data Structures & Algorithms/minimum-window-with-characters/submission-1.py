class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if t == "" : 
            return ""

        t_sig, cur_win = {}, {}

        for char in t:
            t_sig[char] = t_sig.get(char, 0) + 1

        result, res_len = [-1, -1], float("infinity")

        have, need = 0, len(t_sig)
        l = 0
        for r in range(len(s)):
            cur_chr = s[r]
            cur_win[cur_chr] = cur_win.get(cur_chr, 0) + 1

            if cur_chr in t_sig and cur_win[cur_chr] == t_sig[cur_chr]:
                have += 1

            while have==need:
                if (r - l + 1) < res_len:
                    result = [l, r]
                    res_len = r - l + 1

                cur_win[s[l]] -= 1

                if s[l] in t_sig and cur_win[s[l]] < t_sig[s[l]]:
                    have -= 1
                
                l += 1

        l, r = result
        return s[l:r+1] if res_len != float("infinity") else ""

        # ---------------------------

        if t == "":
            return ""

        countT, window = {}, {}
        for char in t:
            countT[char] = countT.get(char, 0) + 1

        have, need = 0, len(countT)
        res, resLen = [-1, -1], float("infinity")
        l = 0
        for r in range(len(s)):
            c = s[r]
            window[c] = 1 + window.get(c, 0)

            if c in countT and window[c] == countT[c]:
                have += 1

            while have == need:
                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = r - l + 1

                window[s[l]] -= 1

                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1
        l, r = res
        return s[l:r+1] if resLen != float("infinity") else ""





        # ----------------------------------------

    

            