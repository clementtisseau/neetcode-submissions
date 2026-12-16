class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # solution with stack
        info = sorted([(p,s) for p,s in zip(position, speed)], reverse=True)

        stack = []
        t_max = 0
        for p,s in info:
            t = (target-p)/s
            if t>t_max:
                stack.append(t)
            t_max = max(t_max, t)
        
        return len(stack)