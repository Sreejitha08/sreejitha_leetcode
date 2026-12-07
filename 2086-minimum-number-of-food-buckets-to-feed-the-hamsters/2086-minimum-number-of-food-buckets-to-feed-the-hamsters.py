class Solution:
    def minimumBuckets(self, h: str) -> int:
        if h[:2]=="HH" or h[-2:]=="HH" or "HHH" in h:
            return -1
        h = list(h)
        n = len(h)
        c = 0
        i = 0
        while i < n:
            if h[i] == '.' or h[i]=='B':
                i += 1
                continue
            if i > 0 and h[i-1] == 'B':
                i += 1
            elif i+1 < n and h[i+1] == '.':
                h[i+1] = 'B'
                c += 1
                i += 1
            elif i > 0 and h[i-1] == '.':
                #h[i-1] = 'B'
                c += 1
                i += 1
            else:
                return -1
        return c