class Solution:
    def minTaps(self, n: int, ranges: List[int]) -> int:
        stack = []
        for i, r in enumerate(ranges):
            if r == 0:
                continue
            
            start, end = max(0, i - r), min(n, i + r)
                        
            if stack and stack[-1][0] <= start and stack[-1][1] >= end:
                continue    
                        
            
            while stack and start <= stack[-1][0]:
                stack.pop()
            
            if len(stack) >= 2 and stack[-2][1] >= start:
                stack.pop()
            
            stack.append([start, end])
        
        taps, remaining = 0, set(range(n))
        while stack:
            start, end = stack.pop()
            for spot in range(start, end):
                remaining.discard(spot)
            taps += 1

            if not remaining:
                return taps
            
        return -1 



            




