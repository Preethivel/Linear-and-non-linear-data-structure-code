class Solution:
    def secondHighest(self, s: str) -> int:
        g=set()
        for i in range(len(s)):
            if s[i].isdigit():
                g.add(int(s[i]))
        g=sorted(g,reverse=True)
        if len(g)<=1:
            return -1
        return g[1]
        
        