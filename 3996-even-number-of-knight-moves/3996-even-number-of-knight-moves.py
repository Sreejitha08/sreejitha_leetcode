class Solution:
    def canReach(self, s: list[int], t: list[int]) -> bool:
        return (s[0]+s[1])%2==(t[0]+t[1])%2