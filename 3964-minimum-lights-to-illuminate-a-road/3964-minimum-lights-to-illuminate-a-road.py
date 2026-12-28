
class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        d = [0] * (n + 1)

        for i in range(n):
            if lights[i] > 0:
                l = max(0, i - lights[i])
                r = min(n - 1, i + lights[i])

                d[l] += 1
                d[r + 1] -= 1

        # Create visibility array
        visible = [False] * n
        cover = 0

        for i in range(n):
            cover += d[i]
            visible[i] = cover > 0

        # Greedy placement
        count = 0
        i = 0

        while i < n:
            if visible[i]:
                i += 1
            else:
                count += 1
                p = min(i + 1, n - 1)
                i = p + 2

        return count
