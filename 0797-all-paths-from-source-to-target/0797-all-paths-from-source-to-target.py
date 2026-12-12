class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        path=[]
        q=[(0,[0])]
        while q:
            u,p=q.pop(0)
            if u==len(graph)-1:
                path.append(p)
            for v in graph[u]:
                q.append((v,p+[v]))
        return (path)