# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        res=n
        i=1
        j=n
        while i<=j:
            m=(i+j)//2
            if isBadVersion(m)==True:
                res=m
                j=m-1
            else:
                i=m+1
        return res