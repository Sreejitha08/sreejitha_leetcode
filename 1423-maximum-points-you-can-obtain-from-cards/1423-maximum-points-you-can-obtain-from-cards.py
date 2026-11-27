class Solution:
    def maxScore(self, c: list[int], k: int) -> int:
        s=0
        n=len(c)
        w=n-k
        mini=0
        for i in range(w):
            mini+=c[i]
            s+=c[i]
        curr=mini
        for i in range(w,n):
            curr+=c[i]
            curr-=c[i-w]
            s+=c[i]
            mini=min(mini,curr)
        return s-mini