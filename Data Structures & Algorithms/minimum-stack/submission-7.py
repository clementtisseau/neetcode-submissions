class MinStack:

    def __init__(self):
        self._stack = []
        self._minstack = []

    def push(self, val: int) -> None:
        self._stack.append(val)
        if self._minstack:
            val = min(val, self._minstack[-1])
        self._minstack.append(val)
        
    def pop(self) -> None:
        if self._stack:
            #del self._stack[-1]
            self._stack.pop()
            #del self._minstack[-1]
            self._minstack.pop()
        

    def top(self) -> int:
        if self._stack:
            return self._stack[-1]
        

    def getMin(self) -> int:
        if self._minstack:
            return self._minstack[-1]
