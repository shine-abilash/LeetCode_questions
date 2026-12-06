class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:
        dead=set(deadends)
        if "0000" in dead:
            return -1
        q=[("0000",0)]
        vis={"0000"}
        while q:
            for i in range(len(q)):
                cur,s=q.pop(0)
                if cur==target:
                    return s
                for i in range(4):
                    d=int(cur[i])
                    for m in[-1,1]:
                        nd=(d+m)%10
                        new=cur[:i]+str(nd)+cur[i+1:]
                        if new not in vis and new not in dead:
                            vis.add(new)
                            q.append((new,s+1))
        return -1