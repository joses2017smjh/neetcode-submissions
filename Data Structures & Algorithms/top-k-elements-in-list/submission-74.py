import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        hsm = {}
        for i in nums:
            hsm[i] = hsm.get(i,0) +1

        heap = []
        for num, count in hsm.items():
            heap.append((-count, num))
        heapq.heapify(heap)

        for i in range(k):
            count, num = heapq.heappop(heap)
            res.append(num)
        
        return res
