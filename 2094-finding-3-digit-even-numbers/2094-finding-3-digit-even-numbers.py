class Solution:
    def findEvenNumbers(self, digits: list[int]) -> list[int]:
        bd={}
        for i in digits:
            if i in bd:
                bd[i]+=1
            else:
                bd[i]=1
        res=[]
        for n in range(100,1000):
            i=n
            if i%2==0:
                d={}
                while i>0:
                    if i%10 in d:
                        d[i%10]+=1
                    else:
                        d[i%10]=1
                    i//=10
                f=True
                for i in d:
                    if i not in bd or d[i]>bd[i]:
                        f=False
                        break
                if f:
                    res.append(n)
        return res
