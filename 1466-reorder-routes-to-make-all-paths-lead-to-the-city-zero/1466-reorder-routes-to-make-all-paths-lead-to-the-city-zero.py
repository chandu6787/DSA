class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        visited=[0]*(n)
        forward_nbrs=[[]*(n) for i in range(n)]
        backward_nbrs=[[]*(n) for i in range(n)]
        for i in range(len(connections)):
            a=connections[i][0]
            b=connections[i][1]
            forward_nbrs[a].append(b)
            backward_nbrs[b].append(a)
        ans=0
        def dfs(node):
            nonlocal ans
            visited[node]=1
            for nbr in forward_nbrs[node]:
                if visited[nbr]==0:
                    ans+=1
                    dfs(nbr)
            for nbr in backward_nbrs[node]:
                if visited[nbr]==0:
                    dfs(nbr)
        dfs(0)
        return ans
        