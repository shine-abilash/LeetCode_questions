from collections import deque
class Solution:
    def minCost(self, grid: list[list[int]]) -> int:
        n=len(grid)
        m=len(grid[0])
        inf=float('inf')
        dis=[[inf]*m for i in range(n)]
        dis[0][0]=0
        q=deque([(0,0)])
        moves=[(0,1),(0,-1),(1,0),(-1,0)]
        while q:
            u,v=q.popleft()
            for i in range(4):
                nx=u+moves[i][0]
                ny=v+moves[i][1]
                if nx>=0 and ny>=0 and nx<n and ny<m:
                    cost=0
                    if grid[u][v]!=i+1:
                        cost=1
                    new_cost=dis[u][v]+cost
                    if new_cost<dis[nx][ny]:
                        dis[nx][ny]=new_cost
                        if cost==0:
                            q.appendleft((nx,ny))
                        else:
                            q.append((nx,ny))
        return dis[-1][-1]
