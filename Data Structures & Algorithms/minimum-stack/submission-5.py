class MinStack:

    def __init__(self):
        self._stack = []
        self._minstack = []

    def push(self, val: int) -> None:
        self._stack.append(val)
        if self._minstack:
            min_val = min(val, self._minstack[-1])
            self._minstack.append(min_val)
        else:
            self._minstack.append(val)

    def pop(self) -> None:
        #self._stack.pop()
        if self._stack:
            del self._stack[-1]
            
            del self._minstack[-1]
        

    def top(self) -> int:
        if self._stack:
            return self._stack[-1]
        

    def getMin(self) -> int:
        if self._minstack:
            return self._minstack[-1]
