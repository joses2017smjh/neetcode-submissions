class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        pls = set()
        count = 0;
        def dfs(x, y):
            if (x < 0 or y < 0 or x >= len(grid) or y >= len(grid[0]) or grid[x][y] != '1' or (x, y) in pls):
                return False
            pls.add((x, y))
            dfs(x+1,  y)
            dfs(x-1, y)
            dfs(x, y + 1)
            dfs(x, y - 1)
            return True

        for x in range(len(grid)):
            for y in range(len(grid[0])):
                if grid[x][y] =="1" and (x,y) not in pls:
                    print(x, y)
                    if dfs(x, y):
                        count += 1
        print(len(pls))
        return count







        