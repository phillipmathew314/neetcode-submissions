class Solution:
    def longestPalindrome(self, s: str) -> str:
        # brute force is evaluating every substring
        # you can do a matrix and evaluate half of it?
        # y n n n n
        # n y n n n
        # n n y n n
        # n n n y n
        # n n n n y

        # evaluate all 1 length, then 2 length, then 3 length, and build up the dp matrix, bottom up
        maxLen = 1
        mat = [[0]*len(s) for _ in range(len(s))]
        for i in range(len(s)):
            mat[i][i] = 1
        res = s[0]
        
        for i in range(len(s)-1):
            if s[i] == s[i+1]:
                mat[i][i+1] = 1
                if maxLen == 1:
                    maxLen = 2
                    res = s[i:i+2]
        
        for length in range(3, len(s)+1):
            for i in range(len(s)+1-length):
                if s[i] == s[i+length-1] and mat[i+1][i+length-2] == 1:
                    mat[i][i+length-1] = 1
                    if maxLen < length:
                        maxLen = length
                        res = s[i:i+length]
        
        return res