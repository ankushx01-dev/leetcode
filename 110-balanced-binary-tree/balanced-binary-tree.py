# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def Check(self,root):
        if not root:
            return 0
        LH=self.Check(root.left)
        if LH==-1:
            return -1
        RH=self.Check(root.right)
        if RH==-1:
            return -1
        if abs(LH-RH)>1:
            return -1
        return 1+max(LH,RH)
    def isBalanced(self, root: TreeNode | None) -> bool:
        if self.Check(root)==-1:
            return False
        return True