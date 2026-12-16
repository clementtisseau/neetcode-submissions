class Solution:
    def isValid(self, s: str) -> bool:
        d_p = {")":"(", "]":"[", "}":"{"}
        stack = []

        for p in s:
            if p in d_p:
                if not stack or d_p[p] != stack.pop():
                    return False
            else:
                stack.append(p)
        
        return len(stack) == 0