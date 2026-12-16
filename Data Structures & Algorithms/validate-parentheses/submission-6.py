class Solution:
    def isValid(self, s: str) -> bool:
        d_p = {")":"(", "]":"[", "}":"{"}
        stack = []

        for p in s:
            if p in "([{":
                stack.append(p)
            else:
                if len(stack) > 0:
                    last_p = stack.pop()
                else:
                    return False
                if d_p[p] != last_p:
                    return False
        
        return len(stack) == 0