import heapq
from collections import deque,Counter

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        count=Counter(tasks)

        heap=[]

        for c in count.values():
            heap.append(-c)
        heapq.heapify(heap)

        queue=deque()
        time=0

        while heap or queue:
            time+=1

            if heap:
                cnt = heapq.heappop(heap) + 1 
                if cnt!=0:
                    queue.append((cnt,time+n))
                
            if queue and queue[0][1]==time:
                    heapq.heappush(heap, queue.popleft()[0])
        return time
        
