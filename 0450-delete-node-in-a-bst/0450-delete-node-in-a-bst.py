# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        def helper(node,val):
            if not node:
                return None
            if val>node.val:
                node.right=helper(node.right,val)
            elif val<node.val:
                node.left=helper(node.left,val)
            else:
                if not node.left and not node.right:
                    return None
                elif not node.left:
                    return node.right
                elif not node.right:
                    return node.left
                else:
                    IS=node.right
                    while IS.left :
                        IS=IS.left
                    node.val=IS.val
                    node.right=helper(node.right,IS.val)
            return node
        return helper(root,key)
        