
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)
        
        n_h = [(target-position[i])/speed[i] for i in range(n)]

        all_info = [[position[i], speed[i], n_h[i]] for i in range(n)]
        all_info.sort()     # sort wrt position, then speed, then n_h.

        max_time = 0

        for i in range(n, 0, -1):
            max_time = max(max_time, all_info[i-1][2])
            all_info[i-1][2] = max_time
        
        return len({all_info[k][2] for k in range(n)})