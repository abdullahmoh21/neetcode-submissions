class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []
        for char in num:
            # 0 - 9 chars can be compared as is
            while stack and char < stack[-1] and k > 0:
                stack.pop()
                k -= 1
            stack.append(char)
        
        while stack and k > 0:
            stack.pop()
            k -= 1
        
        res = "".join(list(stack)).lstrip("0")

        return res or "0"
