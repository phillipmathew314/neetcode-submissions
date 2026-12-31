class Solution:
    def reverseBits(self, n: int) -> int:
        # brute force: just go one by one and-ing with 1, and shift the result by 1 each time
        res = 0
        for i in range(32):
            res <<= 1
            res += (1 & n)
            n >>= 1
        return res