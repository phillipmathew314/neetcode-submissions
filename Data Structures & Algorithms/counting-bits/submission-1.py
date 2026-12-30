class Solution:
    def countBits(self, n: int) -> List[int]:
        if n == 0:
            return [0]
        res = [0,1]
        num = 2
        curPower = 1
        while num <= n:
            if num & (num-1) == 0:
                curPower = num
                res.append(1)
            else:
                res.append(1 + res[num - curPower])
            num += 1
        return res