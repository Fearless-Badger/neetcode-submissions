class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = []
        for word in strs:
            insert = str(len(word)) + "$" + word
            encoded_str.append(insert)
        return ''.join(encoded_str)

        #    4$neet
    def decode(self, s: str) -> List[str]:

        decoded_sentence = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "$":
                j += 1
            
            next_wrd_len = int(s[i : j])

            j += 1
            i = (j + next_wrd_len)
            decoded_sentence.append(s[j : i])

        return decoded_sentence
