class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # option 1 - greedy method where you keep picking the largest coin available. so decision tree where you keep this coin or take the next largest coin

        # option 2 - bottom up. start at smallest denomination, and populate a dp matrix

        # OR, bottom up - ask, what is the smallest way to represent a certain amount?
        # for 12 and [1,5,10], start at 1. 1=1,2=2,3=3,4=4. 
        # check whether you can move up at each level.
        # at 5, you can choose 1, so 5=1
        # then go up - at 10, you can move up, so choose 10. you see that 20 cannot happen, so you figure out that 2 is remaining, and you know 2=2

        # what if you were to do a bfs starting from the lowest coin value
        # or add each coin val and map to 1 in a map. then add each of them to queue, and evaluate if the difference with it and amount exists in map. if not, add the coin with the remaining values to the map and queue

        if amount == 0:
            return 0

        dp = { coin: 1 for coin in coins}
        queue = deque(coins)
        while queue:
            minAtLevel = float('inf')
            for _ in range(len(queue)):
                val = queue.popleft()
                if val == amount:
                    return dp[val]
                if amount-val in dp:
                    minAtLevel = min(minAtLevel, dp[val] + dp[amount-val])
                if minAtLevel == float('inf'):
                    for coin in coins:
                        if val+coin not in dp and val+coin < amount:
                            dp[val+coin] = dp[val] + 1
                            queue.append(val+coin)
            if minAtLevel < float('inf'):
                return minAtLevel
                
        return -1
