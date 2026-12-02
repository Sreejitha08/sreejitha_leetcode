class Solution:
    def maxSumOfSquares(self, num: int, sum: int) -> str:
        if num*9<sum:
            return ""
        if num==0 or sum==0:
            return ""
        res=""
        while sum>9:
            sum-=9
            res+='9'
        if sum>0:
            res+=str(sum)
        res+='0'*(num-len(res))
        return res