class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for p in s:
            if p in "([{":
                stack.append(p)
            else:
                if len(stack)>0:
                    prev_p = stack.pop()
                else: 
                    return False 
                if prev_p == "(" and p ==")":
                    continue
                elif prev_p == "[" and p == "]":
                    continue
                if prev_p == "{" and p =="}":
                    continue
                else:
                    return False
        
        return stack == []
