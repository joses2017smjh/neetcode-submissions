import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hsm = {}
        res = []
        for i in nums:
            hsm[i] = hsm.get(i, 0) + 1

        bucket = [[] for i in range(len(nums) + 1)]

        for num, count in hsm.items():
            bucket[count].append(num)
        for i in range(len(bucket)-1, 0, -1):
            for n in bucket[i]:
                res.append(n)
                k -= 1
                if k == 0:
                    return res
        return res