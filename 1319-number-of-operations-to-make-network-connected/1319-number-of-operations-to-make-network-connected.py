class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        adj=[[] for i in range(n)]
        for u,v in connections:
            adj[u].append(v)
            adj[v].append(u)
        vis=set()
        components=0
        used=0
        for i in range(n):
            if i not in vis:
                components+=1
                vis.add(i)
                q=[i]        
                while q:
                    u=q.pop(0)
                    for v in adj[u]:
                        if v not in vis:
                            vis.add(v)
                            q.append(v)
                            used+=1
        c=len(connections)-used
        if c>=components-1:
            return components-1
        return -1