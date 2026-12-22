class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = ""
        l, r = 0, len(s) -1
        while l < r:
            if s[l].isalnum():
                if s[r].isalnum():
                    if s[l].lower() == s[r].lower():
                        r -= 1
                        l += 1
                    else:
                        return False
                else:
                    r -= 1
            else:
                l += 1
        return True   

