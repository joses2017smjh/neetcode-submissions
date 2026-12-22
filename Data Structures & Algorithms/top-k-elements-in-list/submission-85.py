import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        res = []
        for i in nums:
            freq[i] = freq.get(i, 0) +1
        freqlist = []
        for num, c in freq.items():
            freqlist.append((-c, num))
        
        heapq.heapify(freqlist)

        for i in range(k):
            c, num = heapq.heappop(freqlist)
            res.append(num)
        return res