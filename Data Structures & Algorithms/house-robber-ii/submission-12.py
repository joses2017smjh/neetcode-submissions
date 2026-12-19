class Solution:
    def rob(self, nums: List[int]) -> int:
        def bob(nums):
            rob, rob1, cost = 0, 0, 0
            for i in nums:
                cost = max(i + rob, rob1)
                rob = rob1
                rob1 = cost
            return cost
        return max(nums[0], bob(nums[1:]), bob(nums[:-1]))
        