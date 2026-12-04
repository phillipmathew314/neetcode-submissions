class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        nums = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        res = []
        def backtrack(path, ind):
            if ind == len(digits):
                res.append(path)
                return
            for letter in nums[digits[ind]]:
                backtrack(path + letter, ind+1)
        
        backtrack("", 0)
        return res