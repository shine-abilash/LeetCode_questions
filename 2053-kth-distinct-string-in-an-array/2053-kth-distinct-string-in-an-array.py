from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        c=Counter(arr)
        d=[]
        for i,j in c.items():
            if j==1:
                d.append(i)
        print(d)
        count=1
        for i in arr:
            if i in d and count==k:
                return i
            elif i in d:
                count+=1
        return ''
