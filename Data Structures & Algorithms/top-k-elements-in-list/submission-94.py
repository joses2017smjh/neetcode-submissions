import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        res = []
        for i in nums:
            freq[i] = freq.get(i, 0) +1
        freqlist = [[] for i in range(len(nums) +1)]
        for num, c in freq.items():
            freqlist[c].append(num)

        for i in range(len(freqlist)-1, -1, -1):
            for i in freqlist[i]:
                if k == 0:
                    return res
                else:
                    res.append(i)
                    k -= 1
        '''
        for num, c in freq.items():
            freqlist.append((-c, num))
        
        heapq.heapify(freqlist)

        for i in range(k):
            c, num = heapq.heappop(freqlist)
            res.append(num)
        '''
        return res
        