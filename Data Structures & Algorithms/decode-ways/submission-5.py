class Solution:
    def numDecodings(self, s: str) -> int:
        # maybe we could do this like the stairs problem
        # 1012 -> 1 is one way, 10 is 1 way, 101 is 1 ways, 1012 is 2 ways

        # check if num by itself is valid, if so, keep the count and check if last 2 nums are valid, then add 1
        # if it's a 0, check if the number before it works, and use the count right before then

        # one solution is to do this recursively with a decision tree at each char. start at first char, choose to add the char to the string, or to keep it and add the next char (so evaluate double char). if it's valid alone, add 1 and go down the path. if it's a 0, return 0

        # 1012
        # 1: a. keep 1 and move to next path. b. add next char to existing str, check if valid, then move on.
        # a returned 0. b moves on, now we have 10. a. add 1 to new string. b. add 12 to new string
        # b returns 1, a returns 1, so total is 2

        # for bottom-up, maybe we could go from right to left?

        dp = [0] * (len(s)+1)
        if s[-1] != '0':
            dp[-2] = 1
        
        if len(s) > 1 and s[-2] == '0':
            dp[-3] = 0
        elif len(s) > 1 and int(s[-2:]) <= 26:
            dp[-3] = dp[-2] + 1
        elif len(s) > 1 and int(s[-2:]) > 26:
            dp[-3] = dp[-2]
        else:
            return dp[-2]

        for i in range(len(s)-3, -1, -1):
            if s[i] == '0':
                continue
            if i < len(s) - 1 and int(s[i:i+2]) <= 26:
                dp[i] += dp[i+2]
            dp[i] += dp[i+1]
            
        return dp[0]


