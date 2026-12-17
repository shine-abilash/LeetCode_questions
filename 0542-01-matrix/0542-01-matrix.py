class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        n = len(mat)
        m = len(mat[0])

        q = []
        vis = set()
        sol = [[0]*m for i in range(n)]

        for i in range(n):
            for j in range(m):
                if mat[i][j] == 0:
                    q.append((i,j,0))
                    vis.add((i,j))

        moves = [(0,1),(0,-1),(1,0),(-1,0)]

        while q:
            x,y,s = q.pop(0)
            sol[x][y] = s

            for dx,dy in moves:
                nx = x+dx
                ny = y+dy

                if 0<=nx<n and 0<=ny<m and (nx,ny) not in vis:
                    vis.add((nx,ny))
                    q.append((nx,ny,s+1))

        return sol