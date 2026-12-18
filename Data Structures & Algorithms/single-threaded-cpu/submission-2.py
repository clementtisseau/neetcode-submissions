import heapq
from collections import deque
class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        ans = []

        info = [(t[0], t[1], i) for i,t in enumerate(tasks)]
        heapq.heapify(info)    
        # task with lower start time first

        queue = []
        heapq.heapify(queue)
        # task that can start now, with lower duration first

        tick = 1
        while info or queue:
            
            while len(info)>0 and info[0][0] <= tick: # while there is a task that can start:
                start, dur, i = heapq.heappop(info)
                heapq.heappush(queue, (dur,i,start))
            
            if len(queue)>0:    # if a task can start now
                dur, i, start = heapq.heappop(queue)
                ans.append(i)
                tick += dur

            else:               # if nothing can start
                # tick += 1     # BIG mistake here
                                # we can have a start time = 10^9, so a huge loop
                
                # we know that queue is empty => info is not empty, otherwise the loop is over
                tick = info[0][0]
        
        return ans

