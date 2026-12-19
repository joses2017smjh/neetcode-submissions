class Solution:
    def rob(self, nums: List[int]) -> int:
        rob, rob2 = 0, 0
        cost = 0
        for n in nums:
            cost = max(n + rob, rob2)
            rob = rob2
            rob2 = cost
        return cost 