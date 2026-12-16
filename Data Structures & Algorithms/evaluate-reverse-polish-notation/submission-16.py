class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for t in tokens:
            if t in "+-*/":
                x2 = int(stack.pop())
                x1 = int(stack.pop())
                if t == "+":
                    stack.append(x1+x2)
                elif t == "-":
                    stack.append(x1-x2)
                elif t == "*":
                    stack.append(x1*x2)
                else:
                    stack.append(int(x1/x2))
            else:
                stack.append(int(t))
        
        return stack.pop()