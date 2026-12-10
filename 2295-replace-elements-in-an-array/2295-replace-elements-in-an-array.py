class Solution:
    def arrayChange(self, nums: list[int], op: list[list[int]]) -> list[int]:
        d={}
        for i in range(len(nums)):
            d[nums[i]]=i
        for i,j in op:
            ind=d[i]
            nums[ind]=j
            d[j]=ind
            del d[i]
        return nums