from functools import cache
class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        nums.sort()
        points = []
        for num, count in Counter(nums).items():
            points.append((num, num*count))
        
        @cache
        def dp(i):
            if i >= len(points):
                return 0

            next_idx = i + 2 if i+1 < len(points) and points[i+1][0] == points[i][0] + 1 else i + 1

            return max(points[i][1] + dp(next_idx), dp(i+1))
        
        return dp(0)

