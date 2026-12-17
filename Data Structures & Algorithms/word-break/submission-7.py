class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = {}
        arr = sorted(wordDict, key=len)
        dp[len(s)] = True
        # if s[-1] in wordDict:
        #     dp[len(s)-1] = True
        # else:
        
        for i in range(len(s)-1, -1, -1):
            dp[i] = False
            for word in arr:
                if i+len(word) <= len(s):
                    if s[i:i+len(word)] == word and dp[i+len(word)]:
                        dp[i] = True
                        break
                else:
                    break
        return dp[0]




        # decision tree - add or break if word
        # dp is whether the remaining letters is valid
        # dp = set()
        # stack = [(0, 0)]

        # while stack:
        #     start, cur = stack.pop()
        #     if start == len(s):
        #         return True
        #     curWord = s[start:cur]
        #     for i in range(cur, len(s)):
        #         curWord += s[i]
        #         if curWord in wordDict:
        #             if i+1 in dp:
        #                 continue
        #             stack.append((start, i+1))
        #             stack.append((i+1, i+1))
        #             break
        #     dp.add(start)
        # return False