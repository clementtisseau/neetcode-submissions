class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        p_dict = {")":"(", "]":"[", "}":"{"}

        for p in s:
            if p in "([{":
                stack.append(p)
            else:
                if len(stack)>0:
                    prev_p = stack.pop()
                else:
                    return False
                if p_dict[p] == prev_p:
                    continue
                else:
                    return False
        
        return stack == [] 
