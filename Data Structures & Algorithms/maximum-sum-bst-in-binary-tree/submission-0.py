from functools import cache
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#         # add parent 
class Solution:
    def maxSumBST(self, root: Optional[TreeNode]) -> int:
        max_sum = 0
        def dfs(node):
            nonlocal max_sum
            if not node:
                return float('inf'), float('-inf'), 0, True

            left_min, left_max, left_sum, left_valid = dfs(node.left)
            right_min, right_max, right_sum, right_valid = dfs(node.right)

            if not left_valid or left_max >= node.val:   
                return  None, None, None, False

            if not right_valid or node.val >= right_min:   
                return None, None, None, False

            
            sum_ = node.val + right_sum + left_sum 
            max_sum = max(max_sum, sum_)

            return min(node.val, left_min), max(node.val, right_max), sum_, True

        dfs(root)
        return max_sum




        
