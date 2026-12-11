class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
        cnt=s.count(letter)
        return cnt*100//len(s)
        