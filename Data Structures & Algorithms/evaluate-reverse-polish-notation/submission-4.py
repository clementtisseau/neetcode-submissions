class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for n in tokens:
            if n not in "+-*/":
                stack.append(int(n))
            else : 
                x1 = stack.pop()
                x2 = stack.pop()
                if n == "+":
                    stack.append(x1+x2)
                elif n == "-":
                    stack.append(x2-x1)
                elif n == "*":
                    stack.append(x1*x2)
                elif n == "/":
                    stack.append(int(x2/x1))
        
        return stack[-1]