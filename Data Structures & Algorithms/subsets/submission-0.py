class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # at each step - add nothing, or add the number
        res = []
        def backtrack(cur, ind):
            # res.append(cur[:])
            if ind >= len(nums):
                res.append(cur)
                return
            
            backtrack(cur[:], ind+1)
            cur.append(nums[ind])
            backtrack(cur[:], ind+1)
        
        backtrack([], 0)
        return res