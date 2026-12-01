class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # brute force - check each index's route - n^2
        res = 0
        curGas = 0
        # i = 0
        total = 0
        for i in range(len(gas)):
            curGas += gas[i]-cost[i]
            total += gas[i]-cost[i]
            if curGas < 0:
                res = i+1
                curGas = 0
            # i += 1
        
        if total < 0:
            return -1
        
        return res