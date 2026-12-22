from collections import deque

class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {c: set() for w in words for c in w}
        indeg = {c: 0 for c in adj}
        res = ""

        for i in range(len(words) -1):
            w1 = words[i]
            w2 = words[i+1]
            smallests = min(len(w1), len(w2))

            if (w1[:smallests] == w2[:smallests] and len(w1) > len(w2)):
                return ""
            
            for c in range(smallests):
                if w1[c] == w2[c]:
                    continue
                if w2[c] not in adj[w1[c]]:
                    adj[w1[c]].add(w2[c])
                    indeg[w2[c]] += 1
                break

        dq = deque()

        for c in indeg:
            if indeg[c] == 0:
                dq.append(c)
        
        while dq:
            cur = dq.popleft()
            res += cur
            for c in adj[cur]:
                indeg[c] -= 1
                if indeg[c] == 0:
                    dq.append(c)
        if len(res) != len(adj):
            return "" 

        
        return res
        
