class Solution:
    def resultingString(self, s: str) -> str:
        l=[]
        for i in s:
            if len(l)==0:
                l.append(i)
            else:
                if abs(ord(l[-1])-ord(i))==1 or (l[-1]=='z'and i=='a') or (l[-1]=='a'and i=='z'):
                    l.pop()
                else:
                    l.append(i)
        res=""
        for i in l:
            res+=i
        return res