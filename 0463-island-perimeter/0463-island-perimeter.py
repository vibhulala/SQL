class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        m,n=len(grid),len(grid[0])
        p=0
        for r in range(m):
            for c in range (n):
                if grid[r][c]:
                    p+=4
                    if r and grid[r-1][c]:
                        p-=2
                    if c and grid[r][c-1]:
                        p-=2
        return p