class Solution(object):
    def countSubIslands(self, grid1, grid2):
        n=len(grid1)
        m=len(grid1[0])
        vis=[[False]*m for i in range(n)]
        islands=[]
        moves=[(1,0),(-1,0),(0,1),(0,-1)]
        for i in range(n):
            for j in range(m):
                if grid2[i][j]==1 and not vis[i][j]:
                    q=[(i,j)]
                    vis[i][j]=True
                    island=[]
                    while q:
                        x,y=q.pop(0)
                        island.append((x,y))
                        for nx,ny in moves:
                            dx=x+nx
                            dy=y+ny
                            if 0<=dx<n and 0<=dy<m and grid2[dx][dy]==1 and not vis[dx][dy]:
                                vis[dx][dy]=True
                                q.append((dx,dy))
                    islands.append(island)
        c=0
        for island in islands:
            yes=True
            for i,j in island:
                if grid1[i][j]==0:
                    yes=False
                    break
            if yes:
                c=c+1
        return c