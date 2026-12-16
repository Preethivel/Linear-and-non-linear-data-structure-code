class Solution:
    def rowAndMaximumOnes(self, mat: List[List[int]]) -> List[int]:
        best_row = 0
        best_count = 0
        for i in range(len(mat)):
            ones = sum(mat[i])
            if ones > best_count:
                best_count = ones
                best_row = i
        return [best_row, best_count]
        