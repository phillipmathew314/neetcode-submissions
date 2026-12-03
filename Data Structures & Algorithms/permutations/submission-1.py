class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        seen = [0]*len(nums)
        
        def backtrack(curArr, seen):
            if len(curArr) == len(nums):
                res.append(curArr)
            
            for i in range(len(nums)):
                if seen[i] == 0:
                    seen[i] = 1
                    backtrack(curArr + [nums[i]], seen[:])
                    seen[i] = 0
        
        for i in range(len(nums)):
            seen[i] = 1
            curArr = [nums[i]]
            backtrack(curArr[:], seen[:])
            seen[i] = 0
        
        return res