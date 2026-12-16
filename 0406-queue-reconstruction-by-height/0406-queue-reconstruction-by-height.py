class Solution:
    def reconstructQueue(self, p: list[list[int]]) -> list[list[int]]:
        p.sort(key=lambda x:(-x[0],x[1]))
        res=[]
        for i in p:
            res.insert(i[1],i)
        return res