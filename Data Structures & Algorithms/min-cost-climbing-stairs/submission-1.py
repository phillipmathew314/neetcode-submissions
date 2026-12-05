class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # [1,2,  1,  2,  1,  1,1]
        # [1,2,1+1,2+2,1+2,1+3,1+3]
        if len(cost) <= 2:
            return min(cost)
        
        first, second = cost[0], cost[1]
        for i in range(2, len(cost)):
            first, second = second, min(first, second) + cost[i]
        return min(first, second)