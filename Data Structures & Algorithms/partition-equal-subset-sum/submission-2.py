class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # literally just go through all subsets possible, and keep track of sums with a set? empty set doesnt count because nums are 1-50
        # map can have key be length of subset, and value be the set of sums. when building it, if the length of subset - current key exists in the map, and the sum for that exists, then return true

        # maybe we can use sorting to our advantage

        # take total sum, and divide by 2. if that half sum can be found, then you've got it
        # [2,3,3,4,5,6,7]
        # all possible sums that exist from left to right, at each index? and just keep going until you hit the number or don't. n^2
        dp = set()
        dp_list = []
        target = sum(nums)
        if target % 2 == 1:
            return False
        target /= 2
        # nums.sort()
        for i in range(len(nums)):
            if nums[i] == target:
                return True
            for j in range(len(dp_list)):
                s = dp_list[j] + nums[i]
                if s == target:
                    return True
                if s not in dp:
                    dp.add(s)
                    dp_list.append(s)
            if nums[i] not in dp:
                dp.add(nums[i])
                dp_list.append(nums[i])
        return False
