class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        unt =0
        if not s:
            return True
        for i in range(len(t)):
            if(t[i] == s[unt]):
                unt +=1
                if unt == len(s):
                    return True
        
        return False