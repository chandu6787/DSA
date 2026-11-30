# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        res=[]
        curr=root
        while curr:
            if curr.left is None:
                res.append(curr.val)
                curr=curr.right
            else:
                ip=curr.left
                while ip.right and ip.right!=curr:
                    ip=ip.right
                if ip.right is None:
                    ip.right=curr
                    curr=curr.left
                else:
                    ip.right=None
                    res.append(curr.val)
                    curr=curr.right
        return res
        