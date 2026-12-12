import heapq
class Solution:
    def countPaths(self, n: int, roads: list[list[int]]) -> int:
        MOD = 10**9 + 7
        adj=[[] for i in range(n)]
        for u,v,w in roads:
            adj[u].append((v,w))
            adj[v].append((u,w))
        inf=float('inf')
        dist=[inf]*n
        ways=[0]*n
        dist[0]=0
        ways[0]=1
        q=[(0,0)]
        while q:
            d,node=heapq.heappop(q)
            if d>dist[node]:
                continue
            for v,w in adj[node]:
                new_w=w+d
                if new_w<dist[v]:
                    dist[v]=new_w
                    ways[v]=ways[node]
                    heapq.heappush(q,(new_w,v))
                elif new_w==dist[v]:
                    ways[v]=(ways[v]+ways[node])%MOD
        return ways[-1]