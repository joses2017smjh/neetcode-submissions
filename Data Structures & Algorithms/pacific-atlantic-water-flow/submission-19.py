class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
            
        res = []
        pac, alt = set(), set()
        def dfs(r, c, size, ocean):
            if (r < 0 or r >= len(heights) or c < 0 or c >= len(heights[0]) or heights[r][c] <  size or (r,c) in ocean):
                return
            ocean.add((r, c))
            dfs(r + 1, c, heights[r][c], ocean)
            dfs(r - 1, c, heights[r][c], ocean)
            dfs(r, c + 1, heights[r][c], ocean)
            dfs(r, c -1 , heights[r][c], ocean)

        for i in range (len(heights)):
           # if(i == 0):
            dfs(i, 0, heights[i][0], pac)
            #if i == len(heights) -1:
            dfs(i, len(heights[0]) -1, heights[i][len(heights[0])-1], alt)

        for i in range (len(heights[0])):
            #if(i == 0):
            dfs(0, i, heights[0][i], pac)
            #if i == len(hieights[0]) -1:
            dfs(len(heights) -1, i,  heights[len(heights)-1][i], alt)

        for r, c in alt:
            if (r, c) in pac:
                res.append((r, c))
        return res
        