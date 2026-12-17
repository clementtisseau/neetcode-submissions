import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.h = nums
        heapq.heapify(self.h)          # tout le stream en min-heap
        while len(self.h) > k:         
            # on ne garde que les k plus grands (avec le kème plus grand à la racine)
            heapq.heappop(self.h)

    def add(self, val: int) -> int:
        heapq.heappush(self.h, val)
        if len(self.h) > self.k:         # le heap peut avoir moins de k éléments au début
            heapq.heappop(self.h)
        return self.h[0]
        
