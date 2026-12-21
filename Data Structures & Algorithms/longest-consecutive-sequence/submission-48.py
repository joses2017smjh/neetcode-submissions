class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        test = set()
        res = 0
        for i in nums:
            if i not in test:
                test.add(i)
            
        for i in test:
            if (i - 1) not in test:
                length = 1
                while (length + i in test):
                    length += 1
                res = max(length, res)
        return res