class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if not t:
            return ""

        window = {}
        want = {}

        for ss in t:
            want[ss] = want.get(ss, 0) + 1
        

        ind = [-1, -1]
        size = float("inf")
        hi = len(want)
        l= cur = 0

        for c in range(len(s)):

            cha = s[c]
            window[cha] = window.get(cha, 0 ) + 1

            if cha in want and want[cha] == window[cha]:
                cur += 1
            
            while cur == hi:
                

                h = c

                if h -l + 1 < size:
                    ind = [l, h]
                    size =  h -l + 1
                                
                                
                                
                window[s[l]] -=1

                if s[l] in want and want[s[l]] > window[s[l]]:
                    cur -= 1
                

                l +=1

        l, h = ind
        return s[l:h + 1] if size != float("inf") else ""