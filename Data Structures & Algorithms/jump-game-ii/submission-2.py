class Solution:
    def jump(self, nums: List[int]) -> int:
        level = 0       
        cur_end = 0     
        farthest = 0    

        for idx in range(len(nums) - 1):    
            farthest = max(farthest, idx + nums[idx])
            
            if idx == cur_end:
                level += 1
                cur_end = farthest

        return level