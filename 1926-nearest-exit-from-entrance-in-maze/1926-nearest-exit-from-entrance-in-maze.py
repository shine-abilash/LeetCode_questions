class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:
        n=len(maze)
        m=len(maze[0])
        ex=entrance[0]
        ey=entrance[1]
        moves=[(0,1),(0,-1),(1,0),(-1,0)]
        q=[(ex,ey,0)]
        vis={(ex,ey)}
        while q:
            x,y,s=q.pop(0)
            if (x,y)!=(ex,ey):
                if x==0 or y==0 or x==n-1 or y==m-1:
                    return s
            for dx,dy in moves:
                nx=x+dx
                ny=y+dy
                if 0<=nx<n and 0<=ny<m and (nx,ny) not in vis and maze[nx][ny]=='.':
                    vis.add((nx,ny))
                    q.append((nx,ny,s+1))
        return -1