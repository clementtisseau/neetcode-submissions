class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []

        dpa = {")":"(", "]":"[", "}":"{"}

        for p in s:
            if p in "([{":
                stack.append(p)
            else:
                if len(stack)>0 and dpa[p] == stack[-1]:
                    stack.pop()
                else:
                    return False

        return not stack