class Solution:
    def jump(self, nums: List[int]) -> int:
        visited = set()
        q = deque()
        q.append((0, 0))
        visited.add(0)
        while q:
            level, idx = q.popleft()
            

            if idx == len(nums) - 1:
                return level

            for j in range(1, nums[idx]+1):
                nidx = idx + j

                if nidx >= len(nums):
                    break

                if nidx in visited:
                    continue

                visited.add(nidx)
                q.append((level+1, nidx))
            
