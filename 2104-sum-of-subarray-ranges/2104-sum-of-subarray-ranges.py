class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        c=0
        for i in range(len(nums)-1):
            maxi=nums[i]
            mini=nums[i]
            for j in range(i+1,len(nums)):
                maxi=max(maxi,nums[j])
                mini=min(mini,nums[j])
                c+=(maxi-mini)
        return c