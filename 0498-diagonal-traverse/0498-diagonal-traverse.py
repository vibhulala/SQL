class Solution:
    def findDiagonalOrder(self, mat: List[List[int]]) -> List[int]:

        rows = len(mat)
        cols = len(mat[0])

        result = []

        for d in range(rows + cols - 1):

            diagonal = []

            for i in range(rows):
                j = d - i

                if 0 <= j < cols:
                    diagonal.append(mat[i][j])

            if d % 2 == 0:
                diagonal.reverse()

            result.extend(diagonal)

        return result