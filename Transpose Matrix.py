def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        row=len(matrix)
        col=len(matrix[0])
        res=[]
        for c in range(col):
            h=[]
            for r in range(row):
                h.append(matrix[r][c])
            res.append(h)
        return res
