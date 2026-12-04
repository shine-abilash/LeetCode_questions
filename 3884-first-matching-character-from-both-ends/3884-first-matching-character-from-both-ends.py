class Solution(object):
    def firstMatchingIndex(self, s):
        i=0
        j=len(s)-1
        c=0
        for r in range(len(s)):
            if s[i]==s[j]:
                return c
            i+=1
            j-=1
            c+=1
        else:
            return -1
        
