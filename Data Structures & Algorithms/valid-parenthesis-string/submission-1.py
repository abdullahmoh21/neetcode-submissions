class Solution:
    def checkValidString(self, s: str) -> bool:
        open_s = deque()
        asteriq_s = deque()
        for i, c in enumerate(s):
            if c == "(":
                open_s.append(i)
            elif c == "*":
                asteriq_s.append(i)
            else:
                if open_s:
                    open_s.pop()
                elif asteriq_s:
                    asteriq_s.pop()
                else:
                    return False
        
        while open_s:
            open_idx = open_s.pop() 
            if asteriq_s:
                asteriq_idx = asteriq_s.pop()
                if asteriq_idx < open_idx:
                    return False
            else:
                return False
        return True
            

        

            
