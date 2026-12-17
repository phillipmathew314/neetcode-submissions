class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # decision tree - add or break if word
        # dp is whether the remaining letters is valid

        dp = {}

        def breakWord(ind):
            curWord = ""
            if ind == len(s):
                return True
            for i in range(ind, len(s)):
                curWord += s[i]
                if curWord in wordDict:
                    if i+1 in dp and dp[i+1] == False:
                        continue
                    if breakWord(i+1):
                        return True
                    else:
                        dp[i+1] = False
            return False
        
        return breakWord(0)