class Solution:
    def jump(self, nums: List[int]) -> int:
        # whats the min number of jumps to get to each position?
        # approach 1 - update all future indices with minjumps at each index - this can be O(n^2)
        # approach 2? - keep track of max spot AND num jumps, with a queue?
        # - add (1,2) to queue: iterate to 2, and add any tuples that are greater than 2 to the queue with (jumps+1, cur+dist). while the queue
        # OR keep track of max heap with (maxSpot, -minJumps). keep popping off heap until the max is lower than where your current val is.
        # this wouldn't work if someone's max is higher. so cap it at the last index for tiebreakers based on jump count
        if len(nums) == 1:
            return 0
        curMax, curJumps = min(nums[0], len(nums)-1), 1
        i = 1

        while curMax < len(nums):
            if curMax == len(nums)-1:
                return curJumps
            nextCurMax = curMax
            while i <= curMax:
                if i + nums[i] > nextCurMax:
                    nextCurMax = min(i + nums[i], len(nums)-1)
                i += 1
            curMax = nextCurMax
            curJumps += 1
        return curJumps
