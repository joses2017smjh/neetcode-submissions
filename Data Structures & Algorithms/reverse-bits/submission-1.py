class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            bit = n % 2
            res = 2 * res + bit
            n = n // 2
        return res
        