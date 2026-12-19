import heapq
class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        ans = []

        info = [(x[0], x[1], i) for i, x in enumerate(tasks)]
        heapq.heapify(info) # this is a min-heap: lowest staring time first

        ready = []
        heapq.heapify(ready)
        
        tick = 1
        while info or ready:
            while len(info)>0 and info[0][0] <= tick:
                time, dur, i = heapq.heappop(info)
                heapq.heappush(ready, (dur,i))
            
            # if we can launch a task we do it
            if len(ready)>0:
                dur, i = heapq.heappop(ready)
                ans.append(i)
                tick += dur
            # if we can't - ready is empty - we wait till one task is ready
            else:
                tick = info[0][0]
        
        return ans