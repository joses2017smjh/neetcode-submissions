class Solution:
    def climbStairs(self, n: int) -> int:
       #top bottom 
        memo = {}
        def dfs(num):
            if n == num:
                return 1
            if num > n:
                return 0;
            if num in memo:
                return memo[num]
            memo[num] = dfs(num+1) + dfs(num+2) 
            return memo[num]


        return dfs(0)
       
          