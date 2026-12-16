class Solution:
    def maxDistance(self, grid: list[list[int]]) -> int:
        n=len(grid)
        m=len(grid)
        moves=[(0,1),(0,-1),(1,0),(-1,0)]
        q=[]
        vis=set()
        for i in range(n):
            for j in range(m):
                if grid[i][j]==1:
                    q.append((i,j,0))
                    vis.add((i,j))
        if len(vis)==0 or len(vis)==n*n:
            return -1
        ans=-1
        while q:
            x,y,s=q.pop(0)
            ans=max(ans,s)
            for dx,dy in moves:
                nx=x+dx
                ny=y+dy
                if 0<=nx<n and 0<=ny<m and (nx,ny) not in vis:
                    vis.add((nx,ny))
                    q.append((nx,ny,s+1))
        return ans