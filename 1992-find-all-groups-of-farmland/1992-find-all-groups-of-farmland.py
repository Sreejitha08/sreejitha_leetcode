class Solution:
    def findFarmland(self, l: list[list[int]]) -> list[list[int]]:
        res=[]
        n=len(l)
        m=len(l[0])
        for i in range(n):
            for j in range(m):
                if l[i][j]==1 and (i==0 or l[i-1][j]==0) and (j==0 or l[i][j-1]==0):
                    r1,c1=i,j
                    c2=j
                    while c2+1<m and l[i][c2+1]==1:
                        c2+=1
                    r2=i
                    while r2+1<n and l[r2+1][j]==1:
                        r2+=1
                    res.append([r1,c1,r2,c2])
        return res