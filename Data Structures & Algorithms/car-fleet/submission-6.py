class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)   # du plus proche de la cible au plus loin

        fleets = 0
        max_time = 0
        for p, s in cars:
            time = (target - p) / s
            if time > max_time:     # n'atteint pas la flotte devant → nouvelle flotte
                fleets += 1
                max_time = time
        return fleets