class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # if we see a big number, set a new startpoint at the next smaller one we see. if it keeps increasing keep track of it
        # at each element, we can ask, whats the longest subsequence INCLUDING this? or not including this?

        # brute force: do it for every element, dfs and backtracking

        # dp: we start from the back, and count the longest including this element. we store it in an array
        # but we have to evaluate every possible one, so it would be n^2

        dp = [0]*len(nums)
        res = 1

        for i in range(len(nums) - 1, -1, -1):
            for j in range(i+1, len(nums)):
                if nums[i] < nums[j]:
                    dp[i] = max(dp[i], dp[j] + 1)
                    res = max(res, dp[i])
            if dp[i] == 0:
                dp[i] = 1
        
        return res