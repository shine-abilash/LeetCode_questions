class Solution:
    def maximumMinutes(self, grid: list[list[int]]) -> int:
        n=len(grid)
        m=len(grid[0])
        moves=[(1,0),(-1,0),(0,1),(0,-1)]
        q=[]
        inf=float('inf')
        fire=[[inf]*m for i in range(n)]
        for i in range(n):
            for j in range(m):
                if grid[i][j]==1:
                    fire[i][j]=0
                    q.append((i,j))
        while q:
            x,y=q.pop(0)
            for dx,dy in moves:
                nx=x+dx
                ny=y+dy
                if 0<=nx<n and 0<=ny<m and grid[nx][ny]==0 and  fire[nx][ny]==inf:
                    fire[nx][ny]=fire[x][y]+1
                    q.append((nx,ny))

        def find(t):
            if t>=fire[0][0]:
                return False
            queue=[(0,0,t)]
            vis={(0,0)}
            while queue:
                x,y,t=queue.pop(0)
                if x==n-1 and y==m-1:
                    return True
                for dx,dy in moves:
                    nx=x+dx
                    ny=y+dy
                    nt=t+1
                    if not (0<=nx<n and 0<=ny<m):
                        continue
                    if grid[nx][ny]==2 or (nx,ny) in vis:
                        continue
                    if nx==n-1 and ny==m-1:
                        if nt<=fire[nx][ny]:
                            return True
                    elif nt<fire[nx][ny]:
                        vis.add((nx,ny))
                        queue.append((nx,ny,nt))
            return False

        left,right=0,n*m
        ans=-1
        while left<=right:
            mid=(left+right)//2
            if find(mid):
                ans=mid
                left=mid+1
            else:
                right=mid-1
        if ans==n*m:
            return 10**9
        return ans