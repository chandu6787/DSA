# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        self.NR=None
        def helper(node):
            if not node:
                return 
            helper(node.right)
            helper(node.left)
            node.left=None
            node.right=self.NR
            self.NR=node
        helper(root)
        