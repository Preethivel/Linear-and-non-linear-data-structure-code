class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        f={}
        for ch in arr:
            f[ch]=f.get(ch,0)+1
        for ch in arr:
            if f[ch]==1:
                k-=1
                if k==0:
                    return ch
        return ""
        