class Solution:
    def rob(self, nums: List[int]) -> int:
        # house robber one is max at current spot, which either includes current and -2, or just -1
        # you could have a sliding window approach, and add the 2 arrays to each other? you would just have to keep track of the path, and then subtract while moving along. actually nah

        # do we need to backtrack? or do we just need to look forward and backwards. and keep track of chosen
        # [2,9,8,3,6] -> [6,2,9]

        # OR create 2 arrays, one excluding the last one, and one excluding the first one, and compare.
        if len(nums) <= 2:
            return max(nums)
        
        first, second = nums[0], nums[1]
        for i in range(2, len(nums) - 1):
            first, second = max(first, second), max(nums[i] + first, second)
        
        firstRes = second

        first, second = nums[1], nums[2]
        for i in range(3, len(nums)):
            first, second = max(first, second), max(nums[i] + first, second)
        
        secondRes = second

        return max(firstRes, secondRes)

