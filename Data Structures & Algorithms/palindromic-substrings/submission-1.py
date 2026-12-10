class Solution:
    def countSubstrings(self, s: str) -> int:
        # could either do the DP matrix, or the expanding out
        res = 0
        def expandPalindrome(left, right):
            nonlocal res
            while left >= 0 and right < len(s) and s[left] == s[right]:
                res += 1
                left -= 1
                right += 1
        
        for i in range(len(s)):
            expandPalindrome(i, i)
        
        for i in range(len(s)-1):
            expandPalindrome(i, i+1)
        
        return res