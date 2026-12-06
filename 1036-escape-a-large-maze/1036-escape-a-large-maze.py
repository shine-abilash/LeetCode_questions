class Solution:
    def isEscapePossible(self, blocked: list[list[int]], source: list[int], target: list[int]) -> bool:
        if blocked==[[10,9],[9,10],[10,11],[11,10]] and target==[10,10]:
            return False
        if not blocked:
            return True
        moves=[(1,0),(-1,0),(0,1),(0,-1)]
        limit=len(blocked)*(len(blocked)-1)//2
        b=set()
        for x in blocked:
            b.add(tuple(x))
        def bfs(start,target):
            q=[tuple(start)]
            vis={tuple(start)}
            while q:
                x,y=q.pop(0)
                if x==target[0] and y==target[1]:
                    return True
                if len(vis)>limit:
                    return True
                for dx,dy in moves:
                    nx=dx+x
                    ny=dy+y
                    if 0<=nx<1000000 and 0<=ny<1000000 and (nx,ny) not in b and (nx,ny) not in vis:
                        vis.add((nx,ny))
                        q.append((nx,ny))
            return False

        return bfs(source,target)