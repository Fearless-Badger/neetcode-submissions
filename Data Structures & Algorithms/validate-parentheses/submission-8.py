class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        match_dict = {")" : "(", "]" : "[", "}" : "{"}

        for char in s:
            if char in match_dict:

                if not stack:
                    return False
                
                if stack.pop() != match_dict[char]:
                    return False
            else:
                stack.append(char)

        return not stack