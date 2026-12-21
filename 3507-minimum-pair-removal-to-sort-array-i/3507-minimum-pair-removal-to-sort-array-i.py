class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        c=0
        while True:
            s=True
            for i in range(1,len(nums)):
                if nums[i]<nums[i-1]:
                    s=False
                    break
            if s:
                return c
            mini=float('inf')
            ind=-1
            for i in range(1,len(nums)):
                if nums[i]+nums[i-1]<mini:
                    mini=nums[i]+nums[i-1]
                    ind=i-1
            nums[ind]=mini
            nums.pop(ind+1)
            c+=1
        return c