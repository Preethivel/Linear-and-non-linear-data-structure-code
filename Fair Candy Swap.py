def fairCandySwap(self, aliceSizes: list[int], bobSizes: list[int]) -> list[int]:
        sumA = sum(aliceSizes)
        sumB = sum(bobSizes)
        diff = (sumB - sumA) // 2
        bob_set = set(bobSizes)

        for a in aliceSizes:
            b = a + diff
            if b in bob_set:
                return [a, b]
