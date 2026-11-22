class Solution:
    def checkString(self, s: str) -> bool:
        c1=s.count('a')
        c2=s.count('b')
        s2=(c1*'a')+(c2*'b')
        return s==s2