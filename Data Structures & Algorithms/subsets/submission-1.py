class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # at each step - add nothing, or add the number

        # BACKTRACKING SOLUTION
        # res = []
        # def backtrack(cur, ind):
        #     if ind >= len(nums):
        #         res.append(cur)
        #         return
            
        #     backtrack(cur[:], ind+1)
        #     cur.append(nums[ind])
        #     backtrack(cur[:], ind+1)
        
        # backtrack([], 0)
        # return res

        # ITERATIVE SOLUTION
        res = [[]]
        for num in nums:
            for arr in res[:]:
                res.append(arr+[num])
        return res