class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = deque()
        res = [0 for _ in range(len(temperatures))]
        for idx, t in enumerate(temperatures):
            while stack and stack[-1][0] < t:
                _, prev_idx = stack.pop()
                res[prev_idx] = idx - prev_idx
            
            stack.append((t, idx))
        
        return res

