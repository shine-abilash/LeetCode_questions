class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp=set()
        for a,b in mappings:
            mp.add((a,b))
        for i in range(len(s)-len(sub)+1):
            f=True
            for j in range(len(sub)):
                if sub[j]!=s[i+j]:
                    if (sub[j],s[i+j]) not in mp:
                        f=False
                        break
            if f:
                return True
        return False