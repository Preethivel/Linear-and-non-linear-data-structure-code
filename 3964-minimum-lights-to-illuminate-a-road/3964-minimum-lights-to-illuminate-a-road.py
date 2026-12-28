class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        d = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                d[max(0, i - v)] += 1
                d[min(n - 1, i + v) + 1] -= 1
        cover = [0] * n
        running = 0
        for i in range(n):
            running += d[i]
            cover[i] = running
        cnt=0
        i=0
        while i<n:
            if cover[i]>0:
                i+=1
            else:
                cnt+=1
                i+=3
        return cnt