from collections import deque
class Solution:
    def minimumObstacles(self, grid: list[list[int]]) -> int:
        n=len(grid)
        m=len(grid[0])
        inf=float('inf')
        dist=[[inf]*m for i in range(n)]
        dist[0][0]=0
        q=deque([(0,0)])
        moves=[(0,1),(0,-1),(1,0),(-1,0)]
        while q:
            u,v=q.popleft()
            for dx,dy in moves:
                nx=u+dx
                ny=v+dy
                if nx>=0 and ny>=0 and nx<n and ny<m:
                    cost=grid[nx][ny]
                    new_cost=dist[u][v]+cost
                    if new_cost<dist[nx][ny]:
                        dist[nx][ny]=new_cost
                        if cost==0:
                            q.appendleft((nx,ny))
                        else:
                            q.append((nx,ny))
        return dist[-1][-1]
