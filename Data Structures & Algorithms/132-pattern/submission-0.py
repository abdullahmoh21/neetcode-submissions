class Solution:
    def find132pattern(self, nums: List[int]) -> bool:
        stack = []
        min_ = nums[0]
        for num in nums:
            min_ = min(min_, num)

            while stack and stack[-1][1] <= num:
                stack.pop()
            
            if stack and stack[-1][0] < num:
                return True
            
            stack.append((min_, num))    # where do i get min here?
        
        return False
