class Solution:
    def minimumSum(self, num: int) -> int:
        n=list(str(num))
        n.sort()
        a=int(n[0]+n[2])
        b=int(n[1]+n[3])
        return a+b