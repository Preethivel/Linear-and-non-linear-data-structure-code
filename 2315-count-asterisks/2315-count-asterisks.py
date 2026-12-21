class Solution:
    def countAsterisks(self, s: str) -> int:
        inside=False
        cnt=0
        for ch in s:
            if ch=="|":
                inside=not inside
            elif ch=="*" and not inside:
                cnt+=1
        return cnt