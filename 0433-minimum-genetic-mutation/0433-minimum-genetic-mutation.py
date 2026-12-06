class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        choice=['A','C','G','T']
        q=[(startGene,0)]
        vis={startGene}
        while q:
            gen,s=q.pop(0)
            if gen==endGene:
                return s
            for i in range(8):
                for ch in choice:
                    new=gen[:i]+ch+gen[i+1:]
                    if new in bank and new not in vis:
                        vis.add(new)
                        q.append((new,s+1))
        return -1

