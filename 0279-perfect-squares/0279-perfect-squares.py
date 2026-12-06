class Solution:
    def numSquares(self, n: int) -> int:
        sq=[]
        for i in range(1,n+1):
            if i*i<=n:
                sq.append(i*i)

        q=[(0,0)]
        vis={0}
        while q:
            curr,s=q.pop(0)
            if curr==n:
                return s
            for x in sq:
                new=curr+x
                if new<=n and new not in vis:
                    vis.add(new)
                    q.append((new,s+1))
        return -1