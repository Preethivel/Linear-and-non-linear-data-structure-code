class Solution:
    def greatestLetter(self, s: str) -> str:
        l=set(s)
        for ch in "ZYXWVUTSRQPONMLKJIHGFEDCBA":
            if ch in l and ch.lower() in l:
                return ch
        return ""