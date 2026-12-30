class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(node):
            if not node:
                return (0, True)
            
            left_depth, left_valid = dfs(node.left)
            right_depth, right_valid =  dfs(node.right)

            valid = left_valid and right_valid and abs(right_depth - left_depth) <= 1
            depth = max(left_depth + 1, right_depth + 1)

            return (depth, valid)
        
        return dfs(root)[1]
