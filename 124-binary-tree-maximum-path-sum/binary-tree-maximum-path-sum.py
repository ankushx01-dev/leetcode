# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
   
    def maxPathSum(self, root: TreeNode | None) -> int:
        self.maxi=float('-inf')

        def dfs(node: TreeNode | None) -> int:
            if not node:
                return 0
            
            l = max(0, dfs(node.left))
            r = max(0, dfs(node.right))
            
            # Arch path through current node (updates global max)
            self.maxi = max(self.maxi, l + node.val + r)
            
            # Single branch returned to parent
            return node.val + max(l, r)

        dfs(root)
        return self.maxi