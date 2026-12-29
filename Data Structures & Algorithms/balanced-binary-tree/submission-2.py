class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        valid = True
        def dfs(node):
            nonlocal valid
            if node is None:
                return 0
        
            right_depth = 1 + dfs(node.right)
            left_depth = 1 + dfs(node.left)
            
            if abs(right_depth - left_depth) > 1:
                valid = False

            return max(left_depth, right_depth) #no +1 here?
        
        print(dfs(root))
        return valid