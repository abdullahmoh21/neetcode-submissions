class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        res = []
        for wei in asteroids:
            if wei > 0:
                stack.append(wei)
                continue
                
            if not stack:
                res.append(wei)
                continue

            while stack and abs(wei) > stack[-1]:
                stack.pop()
            
            if stack and stack[-1] == abs(wei):
                stack.pop()
                continue
            
            if not stack:
                res.append(wei)
        res.extend(stack)
        return res