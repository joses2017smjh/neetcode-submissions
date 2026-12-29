class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        hashs = {}
        visit = set()
        for i in range(n):
            hashs[i] = []
        for a, b in edges:
            hashs[a].append(b)
            hashs[b].append(a)

        def dfs(node):
            if node in visit:
                return
            visit.add(node)
            for nei in hashs[node]:
                dfs(nei)
        
        count = 0
        for i in hashs:
            if i not in visit:
                dfs(i)
                count += 1
        return count
        