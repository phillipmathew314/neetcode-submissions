class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # just keep running xor?
        # 0111
        num = 0
        for n in nums:
            num = num ^ n
        return num