class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        n=len(grid)
        m=len(grid[0])
        if grid[0][0]==1:
            return -1
        moves=[(0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)]
        q=[(0,0,1)]
        vis={(0,0)}
        while q:
            x,y,s=q.pop(0)
            if x==n-1 and y==m-1:
                return s
            for dx,dy in moves:
                nx=x+dx
                ny=y+dy
                if 0<=nx<n and 0<=ny<m and (nx,ny) not in vis and grid[nx][ny]==0:
                    vis.add((nx,ny))
                    q.append((nx,ny,s+1))
        return -1