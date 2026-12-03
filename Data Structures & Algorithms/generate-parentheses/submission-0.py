class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # well formed means every open paren has closing paren on the right of it. there are no unattended closing parens
        # so you can keep track of a stack. at every level, you can check if something exists on stack. if there is, then you can add either a closing OR open paren. if something doesn't, then you can only add an open paren.
        # if you close it, pop from stack and pass down (wondering if you even need stack, you could also have an int track the number of open parens remaining)

        res = []

        def backtrack(s, curOpen, openCount):
            if len(s) == n*2:
                res.append(s)
                return
            
            if openCount == n:
                backtrack(s + ")", curOpen - 1, openCount)
            elif curOpen > 0 and openCount < n:
                backtrack(s + "(", curOpen + 1, openCount + 1)
                backtrack(s + ")", curOpen - 1, openCount)
            elif curOpen == 0:
                backtrack(s + "(", curOpen + 1, openCount + 1)
        
        backtrack("", 0, 0)
        return res