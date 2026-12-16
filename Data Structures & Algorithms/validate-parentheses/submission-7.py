class Solution:
    def isValid(self, s: str) -> bool:
        d_p = {")":"(", "]":"[", "}":"{"}
        stack = []

        for p in s:
            if p in d_p:
                if len(stack)>0 and d_p[p] == stack.pop():
                    continue
                else:
                    return False
            else:
                stack.append(p)
        
        return len(stack) == 0