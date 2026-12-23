class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        idx_map = {}
        for idx, num in enumerate(nums):
            if num in idx_map and abs(idx_map[num] - idx) <= k:
                return True
            idx_map[num] = idx
        return False
            
