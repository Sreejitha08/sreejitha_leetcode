class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c=0
        d={}
        for i in s:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        l=[]
        for i in d:
            l.append(d[i])
        l.sort()
        l=l[::-1]
        while(len(l)>k):
            c+=l[-1]
            l.pop()
        return c