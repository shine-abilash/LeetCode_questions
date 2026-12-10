class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos={}
        for i in range(len(nums)):
            pos[nums[i]]=i
        for o,n in operations:
            ind=pos[o]
            nums[ind]=n
            pos[n]=ind
            del pos[o]
        return nums