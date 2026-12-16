class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # solution with stack
        info = sorted([(p,s) for p,s in zip(position, speed)], reverse=True)

        stack = []
        for p,s in info:
            t = (target-p)/s
            if not stack or t>stack[-1]:
                stack.append(t)
        
        return len(stack)