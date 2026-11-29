class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        path = set()
        row, col = len(board), len(board[0])
        def dfs(r, c, ch):
            if(ch == len(word) ):
                return True
            if(r <  0 or c < 0 or r >= row or c >= col  or (r, c) in path or board[r][c] != word[ch]):
                return False
            path.add((r, c))
            res = (dfs(r +1, c, ch +1 ) or dfs(r -1, c, ch + 1) or dfs(r, c-1, ch + 1) or dfs(r, c+1, ch +1))
            path.remove((r, c))
            return res

        for x in range(row):
            for y in range(col):
                if dfs(x, y, 0):
                    return True
        return False