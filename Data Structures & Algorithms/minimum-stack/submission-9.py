class MinStack:

    def __init__(self):
        self._stack = []
        self._minStack = []

    def push(self, val: int) -> None:
        self._stack.append(val)

        minval = min(val, self._minStack[-1]) if len(self._minStack)>0 else val
        self._minStack.append(minval)

    def pop(self) -> None:
        if len(self._stack)>0:
            x = self._stack[-1]
            y = self._minStack[-1]
            del self._stack[-1]
            del self._minStack[-1]
            return x   

    def top(self) -> int:
        if len(self._stack)>0:
            return self._stack[-1]

    def getMin(self) -> int:
        if len(self._minStack)>0:
            return self._minStack[-1]
