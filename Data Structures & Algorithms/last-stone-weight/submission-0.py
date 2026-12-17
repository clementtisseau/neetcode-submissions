import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)

        while len(stones)>=2:
            x = heapq.heappop_max(stones)   # the heavier
            y = heapq.heappop_max(stones)   # the 2nd heavier
            if x>y:
                heapq.heappush_max(stones, x-y)
        
        # Here stones has 1 or 0 elements
        return stones[0] if len(stones)==1 else 0
        