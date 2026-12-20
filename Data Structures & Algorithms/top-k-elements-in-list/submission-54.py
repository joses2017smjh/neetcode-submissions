class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        topp = {}
        for i in nums:
            topp[i] = topp.get(i, 0) + 1
        plss = list(topp.items())
        plss.sort(key = lambda x: x[1], reverse= True)
        for i in range(k):
            res.append(plss[i][0])
        return res