class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # (NOPE) you could do the same exact thing as subsets iteratively, but keep track of frozensets
        # you could also sort, and then its kinda like combination sum where you only add something that's unique?

        nums.sort()
        seen = set()
        res = []

        def backtrack(curArr, ind):
            # if ind >= len(nums):
            #     res.append(curArr)
            #     return
            
            seen = set()
            for i in range(ind, len(nums)):
                if nums[i] not in seen:
                    seen.add(nums[i])
                    res.append(curArr + [nums[i]])
                    backtrack(curArr + [nums[i]], i+1)
        
        backtrack([], 0)

        return res + [[]]