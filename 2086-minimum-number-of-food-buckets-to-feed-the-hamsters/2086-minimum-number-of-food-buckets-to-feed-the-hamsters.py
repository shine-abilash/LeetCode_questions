class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        arr=list(hamsters)
        n=len(hamsters)
        c=0
        for i in range(n):
            if arr[i]=='H':
                if i>0 and arr[i-1]=='B':
                    continue
                elif i<n-1 and arr[i+1]=='.':
                    arr[i+1]='B'
                    c=c+1
                elif i>0 and arr[i-1]=='.':
                    arr[i-1]='B'
                    c=c+1
                else:
                    return -1
        return c