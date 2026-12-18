class Solution:
    def convertTime(self, current: str, correct: str) -> int:
        def to_minutes(t):
            h, m = t.split(":")
            return int(h) * 60 + int(m)

        diff = to_minutes(correct) - to_minutes(current)
        count = 0
        for step in [60, 15, 5, 1]:
            count += diff // step
            diff %= step
        return count