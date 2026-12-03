class Solution:
    def checkValidString(self, s: str) -> bool:
        # opt 1: 2 stacks. 1 for opens and 1 for stars. keep track of indices

        opens = []
        stars = []

        for i in range(len(s)):
            if s[i] == '(':
                opens.append(i)
            elif s[i] == ')':
                if opens:
                    opens.pop()
                elif stars:
                    stars.pop()
                else:
                    return False
            else:
                stars.append(i)
        
        if not opens:
            return True
        
        while opens:
            if not stars or opens[-1] > stars[-1]:
                return False
            opens.pop()
            stars.pop()
        
        return True
        

