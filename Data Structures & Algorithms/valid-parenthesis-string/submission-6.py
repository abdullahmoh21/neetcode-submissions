class Solution:
    def checkValidString(self, s: str) -> bool:
        # this solution is O(n) with O(n) space. could we imporve the space complexity?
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
        
        while open_s and asteriq_s:
            if asteriq_s.pop() < open_s.pop():
                return False
            
        return not open_s
            

        

            
