class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        mapOfd = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz" 
        }
        def backtrack(i, charlist):
            if(len(digits) == len(charlist)):
                res.append(charlist)
                return
            for c in mapOfd[digits[i]]:
                backtrack(i+1,charlist + c )

            
        if digits:
            backtrack(0, "")
        return res
