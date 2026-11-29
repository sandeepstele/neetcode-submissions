import heapq    
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        heap=[]

        for i in stones:
            heap.append(-i)
        heapq.heapify(heap)


        while len(heap)>1:
            y= -heapq.heappop(heap)
            x= -heapq.heappop(heap)

            if y!=x:
                heapq.heappush(heap,-(y-x))
            
        if heap:
                return -heap[0]
        
        return 0