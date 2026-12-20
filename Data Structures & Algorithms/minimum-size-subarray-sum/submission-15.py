class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        ans = float("inf")
        l, sums = 0, 0
        for r in range(len(nums)):
            sums += nums[r]

            while sums >= target:
                ans = min(ans, r-l + 1)
                sums -= nums[l]
                l +=1
                
        if ans == float("inf"):
             return 0
        return ans