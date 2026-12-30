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

            valid = left_valid and right_valid

            if node.val <= left_max or node.val >= right_min or not valid:
                return 0, 0, 0, False

            cur_sum = left_sum + right_sum + node.val
            max_sum = max(max_sum, cur_sum)

            return min(node.val, left_min), max(node.val, right_max), cur_sum, True
            
        dfs(root)
        return max_sum 





        
