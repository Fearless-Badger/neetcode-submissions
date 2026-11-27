class Solution:

    def encode(self, strs: List[str]) -> str:
        #res = ''
        #for string in strs:
        #    res += str(len(string)) + '#' + string
        #return res

        return''.join(f'{len(string)}#{string}' for string in strs)

    def decode(self, s: str) -> List[str]:

        res = []
        cur = 0
        while cur < len(s):
            temp = cur
            while s[temp] != '#':
                temp += 1
            string_length = int(s[cur:temp])

            cur = temp + 1
            temp = cur + string_length

            res.append(s[cur:temp])
            cur = temp

        return res


