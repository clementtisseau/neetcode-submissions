class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n_cars = len(position)
        info = [(position[i], speed[i]) for i in range(n_cars)]
        info.sort()

        time = [(target-p)/s for p,s in info]

        n_fleets = 0
        max_time = 0
        for i in range(n_cars-1, -1, -1):
            if time[i] > max_time:
                n_fleets += 1
            max_time = max(max_time, time[i])

        return n_fleets