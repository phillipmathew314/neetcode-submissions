class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = []

        def backtrack(curSum, curArr, ind):
            if ind >= len(nums) or curSum + nums[ind] > target:
                return
            
            if curSum + nums[ind] == target:
                res.append(curArr + [nums[ind]])
                return
            
            backtrack(curSum + nums[ind], curArr + [nums[ind]], ind)
            backtrack(curSum, curArr, ind+1)
        
        backtrack(0, [], 0)
        return res