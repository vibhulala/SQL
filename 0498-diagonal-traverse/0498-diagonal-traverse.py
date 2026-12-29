class Solution:
    def findDiagonalOrder(self, mat: list[list[int]]) -> list[int]:

        rows = len(mat)
        cols = len(mat[0])

        res = []
        r, c = 0, 0

        for _ in range(rows * cols):

            res.append(mat[r][c])

            # Up-Right direction (even)
            if (r + c) % 2 == 0:

                if c == cols - 1:
                    r += 1

                elif r == 0:
                    c += 1

                else:
                    r -= 1
                    c += 1

            # Down-Left direction (odd)
            else:

                if r == rows - 1:
                    c += 1

                elif c == 0:
                    r += 1

                else:
                    r += 1
                    c -= 1

        return res