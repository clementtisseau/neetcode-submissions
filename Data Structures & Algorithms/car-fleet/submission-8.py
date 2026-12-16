class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        info = [(p, s) for p, s in zip(position, speed)]
        info.sort()

        n_fleet = 0
        max_t = 0

        for i in range(len(position)-1, -1, -1):
            p, s = info[i]
            t = (target-p)/s
            if t > max_t:
                n_fleet += 1
            max_t = max(max_t, t)

        return n_fleet
