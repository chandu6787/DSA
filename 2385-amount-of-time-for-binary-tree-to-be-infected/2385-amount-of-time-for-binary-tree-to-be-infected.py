# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def amountOfTime(self, root: TreeNode | None, start: int) -> int:
        parents={}
        sourceNode=None
        def mark(node):
            nonlocal sourceNode
            q=deque([node])
            while q:
                n=len(q)
                for i in range(n):
                    curr=q.popleft()
                    if curr.val==start:
                        sourceNode=curr
                    if curr.left:
                        parents[curr.left]=curr
                        q.append(curr.left)
                    if curr.right:
                        parents[curr.right]=curr
                        q.append(curr.right)
        mark(root)
        q=deque([sourceNode])
        visited={sourceNode}
        time=-1
        while q:
            n=len(q)
            for i in range(n):
                node=q.popleft()
                for nbr in (node.left,node.right,parents.get(node)):
                    if nbr and nbr not in visited:
                        visited.add(nbr)
                        q.append(nbr)
            time+=1
        return time

            
        