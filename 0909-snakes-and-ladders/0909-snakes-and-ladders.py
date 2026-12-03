class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        n=len(board)
        q=[(1,0)]
        v={1}
        while q:
            curr,step=q.pop(0)
            if curr==n*n:
                return step
            for i in range(1,7):
                net=curr+i
                if net>n*n:
                    break
                r=(n-1)-(net-1)//n
                c=(net-1)%n
                if ((n-1-r)%2)==1:
                    c=n-1-c
                if board[r][c]!=-1:
                    net=board[r][c]
                if net not in v:
                    v.add(net)
                    q.append([net,step+1])
        return -1