import heapq
from collections import deque
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        heap = []
        time = 0
        freq = {}
        for t in tasks:
            freq[t] = freq.get(t, 0) + 1
        
        for count in freq.values():
            heap.append(-count)
        cooldown = deque()

        heapq.heapify(heap)

        while heap or cooldown:
            time += 1

            if cooldown and cooldown[0][1] <= time:
                count, rea = cooldown.popleft()
                heapq.heappush(heap, count)
                

            if heap:
                count = heapq.heappop(heap)
                count += 1
                if count < 0:
                    cooldown.append((count, n+ time + 1))
                    #heapq.heappush(heap, (count, lett)) 
            '''  
            for i in range(len(heap)):
                count, lett = heapq.heappop(heap)
                count += 1
                time += 1
                if count < 0:
                    heapq.heappush(heap, (count, lett))
                if len(heap) <=1:
                    time += 1
            '''
        return time
                

            



        
        