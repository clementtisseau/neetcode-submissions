import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
    
        d_og = [(x**2+y**2,[x,y]) for x,y in points]
        
        heapq.heapify(d_og) # the closest point is on top

        ans = []
        for i in range(k):
            d, coord = heapq.heappop(d_og)
            ans.append(coord)
        
        return ans
