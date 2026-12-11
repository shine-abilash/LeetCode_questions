import heapq
class Solution:
    def findTheCity(self, n: int, edges: list[list[int]], distanceThreshold: int) -> int:
        adj=[[] for i in range(n)]
        m=float('inf')
        ans=None
        for u,v,w in edges:
            adj[u].append((v,w))
            adj[v].append((u,w))
        for i in range(n):
            dist=[float('inf')]*n
            dist[i]=0
            q=[(0,i)]
            while q:
                d,node=heapq.heappop(q)
                if d>dist[node]:
                    continue
                for v,w in adj[node]:
                    new_w=d+w
                    if new_w<dist[v]:
                        dist[v]=new_w
                        heapq.heappush(q,(new_w,v))
            c=0
            for j in range(n):
                if j!=i and dist[j]<=distanceThreshold:
                    c=c+1
            
            if c<=m:
                m=c
                ans=i
        return ans