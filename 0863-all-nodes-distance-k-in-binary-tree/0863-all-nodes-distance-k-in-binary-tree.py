# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        parents={}
        def mark(node):
            q=deque([node])
            while q:
                n=len(q)
                for i in range(n):
                    curr=q.popleft()
                    if curr.left:
                        parents[curr.left]=curr
                        q.append(curr.left)
                    if curr.right:
                        parents[curr.right]=curr
                        q.append(curr.right)
        mark(root)
        q=deque([target])
        visited={target}
        dist=0
        while q:
            n=len(q)
            if dist==k:
                break
            for i in range(n):
                node=q.popleft()
                for nbr in (node.left,node.right,parents.get(node)):
                    if nbr and nbr not in visited:
                        visited.add(nbr)
                        q.append(nbr)
            dist+=1
        return [node.val for node in q]

