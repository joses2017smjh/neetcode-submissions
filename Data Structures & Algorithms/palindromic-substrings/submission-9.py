class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0
        for i in range(len(s)):
            r, l  = i, i
            while(l >= 0 and len(s) > r and s[r] == s[l]):
                l -= 1
                r += 1
                count += 1
            
            r, l = i+1, i
            while (l >= 0 and len(s) > r and s[r] == s[l]):
                r += 1
                l -= 1
                count += 1
        return count
