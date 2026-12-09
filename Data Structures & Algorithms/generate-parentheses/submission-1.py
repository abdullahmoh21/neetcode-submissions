class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res=[]
        def dfs(to_open, to_close, cur_string):
            if to_open == 0 and to_close == 0:
                res.append(cur_string)
            
            # added a bracket branch
            if to_open > 0:
                dfs(to_open - 1, to_close + 1, cur_string + "(")
            
            # close a bracket branch
            if to_close > 0:
                dfs(to_open , to_close - 1, cur_string + ")")

        dfs(n, 0, "")
        return res

# n = 2
# to_open = 0, to_close = 0
# (())

# n = 2 
# steps 1
# to_open = 2 '('    to_close=0 ')'

# "([here]"
#       |
#       |
#       ---> cur_string="((" to_open=9
#       |
#       ---> cur_string="()" to_open=10




