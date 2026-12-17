class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # keep track of maxProduct and previousProduct? actually, you can make a big number by multiplying an even number of negs
        
        # at each num, you can choose to keep or not and reset. 2, 8, branch into -24 and keep last known neg number, while keeping track of maxProduct. that way if there's an odd

        # keep track of number of negs? or keep track of both largest neg product and largest pos product
        maxProduct = nums[0]
        negProduct = nums[0] if nums[0] < 0 else 0
        posProduct = nums[0] if nums[0] > 0 else 0

        for i in range(1, len(nums)):
            # print(posProduct, negProduct, maxProduct)
            if nums[i] < 0:
                if negProduct == 0:
                    negProduct = posProduct*nums[i]
                    posProduct = 0
                else:
                    if posProduct:
                        negProduct, posProduct = posProduct*nums[i], negProduct*nums[i]
                    else:
                        negProduct, posProduct = nums[i], negProduct*nums[i]
            elif nums[i] > 0:
                negProduct *= nums[i]
                if posProduct == 0:
                    posProduct = nums[i]
                else:
                    posProduct *= nums[i]
            else:
                negProduct = posProduct = 0
            maxProduct = max(maxProduct, negProduct, posProduct)
        
        return maxProduct