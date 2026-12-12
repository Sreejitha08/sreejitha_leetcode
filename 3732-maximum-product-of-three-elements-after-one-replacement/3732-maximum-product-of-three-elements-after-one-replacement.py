class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res=[]
        for i in nums:
            res.append(abs(i))
        res.sort()
        pro=res[-1]*res[-2]*(10**5)
        return pro