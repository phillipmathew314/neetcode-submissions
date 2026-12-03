class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = set()
        # for the current array - keep track of a set of visited numbers and not?
        
        def backtrack(curSum, curArr, ind):
            if curSum == target:
                res.add(tuple(curArr))
                return
            if ind >= len(candidates) or curSum > target:
                return
            
            seen = set()
            for i in range(ind, len(candidates)):
                if candidates[i] not in seen:
                    seen.add(candidates[i])
                    backtrack(curSum + candidates[i], curArr + [candidates[i]], i+1)
        
        seen = set()
        for i in range(len(candidates)):
            if candidates[i] not in seen:
                seen.add(candidates[i])
                backtrack(candidates[i], [candidates[i]], i+1)
        return [list(tup) for tup in res]




        # res = []
        # candidates.sort()

        # def backtrack(index: int, targ: int, path: list):
        #     if index >= len(candidates) or targ < 0:
        #         return
            
        #     if targ - candidates[index] == 0:
        #         path.append(candidates[index])
        #         res.append(path[:])
        #         path.pop()
            
        #     if targ - candidates[index] > 0:
        #         path.append(candidates[index])
        #         backtrack(index + 1, targ - candidates[index], path)
        #         path.pop()
            
        #     while index < len(candidates) - 1 and candidates[index] == candidates[index + 1]:
        #         index += 1
        #     if targ > 0:
        #         backtrack(index + 1, targ, path)

        # backtrack(0, target, [])
        # return res
