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