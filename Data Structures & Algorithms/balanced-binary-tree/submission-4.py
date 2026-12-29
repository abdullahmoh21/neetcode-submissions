class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(node):
            if node is None:
                return (0, True)

            left_depth, left_valid = dfs(node.left)
            right_depth, right_valid = dfs(node.right)

            valid = left_valid and right_valid and abs(left_depth - right_depth) <= 1
            depth = 1 + max(left_depth, right_depth)

            return (depth, valid)

        return dfs(root)[1]