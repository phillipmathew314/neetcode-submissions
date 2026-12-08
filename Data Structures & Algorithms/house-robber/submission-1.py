class Solution:
    def rob(self, nums: List[int]) -> int:
        # keep track of last 2 maxes and keep updating
        if len(nums) <= 2:
            return max(nums)
        
        firstMax, secondMax = nums[0], max(nums[0], nums[1])
        for i in range(2, len(nums)):
            firstMax, secondMax = secondMax, max(firstMax+nums[i], secondMax)
        
        return max(firstMax, secondMax)