class Solution:
    def numDecodings(self, s: str) -> int:
        # 1012
        # 1: a. keep 1 and move to next path. b. add next char to existing str, check if valid, then move on.
        # a returned 0. b moves on, now we have 10. a. add 1 to new string. b. add 12 to new string
        # b returns 1, a returns 1, so total is 2

        # for bottom-up, maybe we could go from right to left?
        first = second = 0
        if s[-1] != '0':
            second = 1
        
        if len(s) > 1 and s[-2] == '0':
            first = 0
        elif len(s) > 1 and int(s[-2:]) <= 26:
            first = second + 1
        elif len(s) > 1 and int(s[-2:]) > 26:
            first = second
        else:
            return second

        for i in range(len(s)-3, -1, -1):
            if s[i] == '0':
                first, second = 0, first
                continue
            new_first = 0
            if i < len(s) - 1 and int(s[i:i+2]) <= 26:
                new_first += second
            new_first += first
            first, second = new_first, first
            
        return first


