class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = s[0]
        maxLen = 1

        def expandPalindrome(left, right):
            nonlocal res, maxLen
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > maxLen:
                    maxLen = right - left + 1
                    res = s[left:right+1]
                left -= 1
                right += 1

        # odds
        for i in range(1, len(s)-1):
            expandPalindrome(i-1, i+1)

        # evens
        for i in range(len(s)-1):
            expandPalindrome(i, i+1)
        
        return res

        #### DP APPROACH
        # maxLen = 1
        # mat = [[0 if i != j else 1 for j in range(len(s))] for i in range(len(s))]
        # res = s[0]
        
        # for i in range(len(s)-1):
        #     if s[i] == s[i+1]:
        #         mat[i][i+1] = 1
        #         if maxLen == 1:
        #             maxLen = 2
        #             res = s[i:i+2]
        
        # for length in range(3, len(s)+1):
        #     for i in range(len(s)+1-length):
        #         if s[i] == s[i+length-1] and mat[i+1][i+length-2] == 1:
        #             mat[i][i+length-1] = 1
        #             if maxLen < length:
        #                 maxLen = length
        #                 res = s[i:i+length]
        
        # return res