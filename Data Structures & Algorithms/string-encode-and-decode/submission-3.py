class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = []
        for word in strs:
            insert = str(len(word)) + '#' + word
            encoded_str.append(insert)
        return ''.join(encoded_str)

        # ----- 200#neet
    def decode(self, s: str) -> List[str]:
        decoded_sentence = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            i = j + 1
            j = i + length
            decoded_sentence.append(s[i : j])
            i  =j

        return decoded_sentence