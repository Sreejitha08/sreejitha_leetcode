class Solution:
    def secondHighest(self, s: str) -> int:
        max1=-1
        max2=-1
        for i in s:
            if i.isdigit():
                n=int(i)
                if n>max1:
                    max2=max1
                    max1=n
                elif n>max2 and n!=max1:
                    max2=n
        return max2