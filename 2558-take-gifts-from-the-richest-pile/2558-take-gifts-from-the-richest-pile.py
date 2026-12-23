import math
class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        for i in range(k):
            i=gifts.index(max(gifts))
            gifts[i]=math.isqrt(gifts[i])
        return sum(gifts)