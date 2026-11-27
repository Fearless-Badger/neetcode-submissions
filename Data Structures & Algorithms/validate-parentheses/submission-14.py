class Solution:
    def isValid(self, s: str) -> bool:
        closed_to_open = {
            "{" : "}",
            "(" : ")",
            "[" : "]"
        }
        stack = []
        idx = 0
        while idx < len(s):
            char = s[idx]
            if char in closed_to_open.keys():
                stack.append(char)
            if char in closed_to_open.values():
                if not stack:
                    return False
                last_char = stack.pop()
                if char != closed_to_open[last_char]:
                    return False
            idx += 1

        return False if stack else True
