class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        match_dict = {")" : "(", "]" : "[", "}" : "{"}

        for char in s:
            if char==")" or char=="]" or char =="}":

                if not stack:
                    return False
                
                last_char = stack.pop()
                if last_char != match_dict[char]:
                    return False
            else:
                stack.append(char)

        return not stack