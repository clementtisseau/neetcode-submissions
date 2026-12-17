class Solution:
    def isValid(self, s: str) -> bool:
        pd = {")":"(", "]":"[", "}":"{"}
        stack = []
        for p in s:
            if p in "([{":
                stack.append(p)
            else:
                if len(stack)>0 and stack[-1]==pd[p]:
                    stack.pop()
                else:
                    return False
        
        return len(stack)==0