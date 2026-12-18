import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.h = nums
        heapq.heapify(self.h)
        while len(nums)>k:
            heapq.heappop(self.h)

    def add(self, val: int) -> int:
        heapq.heappush(self.h, val) # we add the new element

        if len(self.h)>self.k:      # if we now have more than k, we pop
            heapq.heappop(self.h)
        return self.h[0]
