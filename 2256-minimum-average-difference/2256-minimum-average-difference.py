class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        total=sum(nums)
        mini=float('inf')
        n=len(nums)
        c1=0
        ind=-1
        for i in range(len(nums)):
            c1+=nums[i]
            c2=total-c1
            n1=c1//(i+1)
            n2=0
            if i==n-1:
                n2=0
            else:
                n2=c2//(n-i-1)
            if abs(n1-n2)<mini:
                mini=abs(n1-n2)
                ind=i
        return ind