class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = {"+": lambda x, y: x + y, "-": lambda x, y: x - y, "*": lambda x, y: x * y, "/": lambda x, y: x / y}
        stack = []

        for t in tokens:
            if t in ops:
                y = stack.pop()
                x = stack.pop()
                stack.append(int(ops[t](x,y)))
            else:
                stack.append(int(t))

        return stack.pop()