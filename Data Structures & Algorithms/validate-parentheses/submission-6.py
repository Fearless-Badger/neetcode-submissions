class Solution:
    def isValid(self, s: str) -> bool:
        validate = {')' : '(', ']' : '[', '}' : '{'}
        stack = []

        for char in s:
            if char in validate:
                if stack and validate[char] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)

        if not stack:
            return True
        else:
            return False