class Solution:
    def checkpal(self, i, j, s):
        while i < j:
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1
        return True
    def partition(self, s: str) -> List[List[str]]:
        res = []
        part=[]
        def dfs(st):
            if st >= len(s):
                print(part)
                res.append(part.copy())
            for i in range(st, len(s)):
                if self.checkpal(st, i, s):
                    part.append(s[st:i+1])
                    print(s[st:i+1])
                    dfs(i+1)
                    part.pop()
            return

        dfs(0)
        print(res)
        return res
        
