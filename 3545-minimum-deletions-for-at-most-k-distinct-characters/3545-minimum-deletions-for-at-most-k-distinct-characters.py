from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c=Counter(s)
        arr=sorted(c.values())
        ans=0
        for i in range(len(arr)-k):
            ans+=arr[i]
        return ans