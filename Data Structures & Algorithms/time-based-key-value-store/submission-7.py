from collections import defaultdict

class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)   # key -> [(timestamp, value), ...] trié par timestamp

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        values = self.store.get(key, [])
        left, right = 0, len(values) - 1
        res = ""
        while left <= right:
            mid = (left + right) // 2
            if values[mid][0] <= timestamp:
                res = values[mid][1]     # candidat valide, on cherche plus à droite
                left = mid + 1
            else:
                right = mid - 1
        return res