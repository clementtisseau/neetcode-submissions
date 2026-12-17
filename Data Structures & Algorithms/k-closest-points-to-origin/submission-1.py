from math import sqrt
import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
    
        d_og = [(sqrt(x**2+y**2),[x,y]) for x,y in points]
        
        heapq.heapify(d_og) # the closest point is on top

        ans = []
        for i in range(min(k, len(points))):
            d, coord = heapq.heappop(d_og)
            ans.append(coord)
        
        return ans
