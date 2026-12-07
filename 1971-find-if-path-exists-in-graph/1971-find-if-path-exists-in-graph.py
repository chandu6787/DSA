class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        if source==destination:
            return True
        graph=[[] for i in range(n)]
        for i in range(len(edges)):
            a=edges[i][0]
            b=edges[i][1]
            graph[a].append(b)
            graph[b].append(a)
        visited=[0]*(n)
        def bfs(graph,visited,s):
            q=deque([s])
            while q:
                n=len(q)
                for i in range(n):
                    node=q.popleft()
                    for nbr in graph[node]:
                        if visited[nbr]==0:
                            visited[nbr]=1
                            q.append(nbr)
        bfs(graph,visited,source)
        if visited[destination]:
            return True
        return False
