class Solution:
    def partition(self, s: str) -> List[List[str]]:
        # what is the base case? if it's 1 letter, its a palindrome. if it's 2 matching letters consecutively, it's a palindrome
        # brute force: backtrack through every possible substring, and evaluate whether each is a palindrome
        # bottom-up: make a matrix that says whether [start,end] is a palindrome
        # or make a list of all palindromes for each index's start

        # backtracking and DP - should I include this character in the existing substring, or have it be part of a new substring?
        # lets try a solution where we evaluate every substring for whether its a palindrome, and store all palindrome ends for a particular index.
        # so aab -> 0: [0, 1], 1: [1], 2: [2]
        res = []
        palindromes = defaultdict(list)

        def isPalindrome(i, j):
            while i < j and s[i] == s[j]:
                i += 1
                j -= 1
            return i >= j

        for i in range(len(s)):
            for j in range(i, len(s)):
                if isPalindrome(i, j):
                    palindromes[i].append(j+1)

        def backtrack(path, ind):
            if ind == len(s):
                res.append(path)
            for end in palindromes[ind]:
                backtrack(path + [s[ind:end]], end)
        
        backtrack([], 0)
        return res

        # res = []
        # mat = [[-1 if r != c else 1 for c in range(len(s))] for r in range(len(s))]

        # def isPalindrome(start, end) -> bool:
        #     string = s[start][end]
        #     left = 0
        #     right = len(string)
        #     while left < right and string[left] == string[right]:
        #         left += 1
        #         right -= 1
            
        #     if left > right:
        #         mat[start][end] = 1
        #         return True
        #     return False

        # def backtrack(path, curStart, curEnd):
        #     if ind == len(s):
        #         res.append(path)
        #         return
            
        #     for i in range(curEnd, len(s)):
        #         backtrack(path[:], curStart, curEnd+1)
        #         if mat[curStart][curEnd] == 1:
        #             backtrack(path + [s[curStart:curEnd+1]], curEnd+1, curEnd+1)

        # backtrack([], 0, 0)
        # return res