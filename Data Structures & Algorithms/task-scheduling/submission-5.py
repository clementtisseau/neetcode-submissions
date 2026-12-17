import heapq
from collections import deque
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        f_d = {}
        for t in tasks:
            f_d[t] = f_d.get(t, 0) + 1

        f = [(freq_t, t) for t,freq_t in f_d.items()]
        
        heapq.heapify_max(f)    # highest freq on top

        queue = deque([])

        ans = []
        tick = 0
        while f or queue:
            tick += 1

            while len(queue)>0 and queue[0][2]==tick:
                # if a waiting task is now available again
                freq_t, t, _ = queue.popleft()
                heapq.heappush_max(f, (freq_t,t))

            if len(f)>0:
                # A task is available now
                freq_t, t = heapq.heappop_max(f)
                if freq_t>1:
                    queue.append((freq_t-1, t, tick+n+1))
        
        return tick

        
            
            


            



