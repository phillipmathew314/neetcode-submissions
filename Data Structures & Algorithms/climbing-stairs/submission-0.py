class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        
        first = 1
        second = 2
        for i in range(3, n):
            first, second = second, first + second
        return first + second
