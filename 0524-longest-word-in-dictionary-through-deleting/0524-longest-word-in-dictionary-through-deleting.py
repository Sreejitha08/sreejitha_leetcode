class Solution:
    def findLongestWord(self, s: str, dictionary: list[str]) -> str:
        dictionary.sort(key=lambda x:(-len(x),x))
        for k in dictionary:
            i=0
            j=0
            while i<len(s) and j<len(k):
                if s[i]==k[j]:
                    j+=1
                i+=1
            if j==len(k):
                return k
        return ""