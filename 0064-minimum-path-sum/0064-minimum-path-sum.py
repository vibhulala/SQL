class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m=len(grid)
        n=len(grid[0])
        dp={}
        def solve(i,j):
            #base case 1- for termination when moving outside the grid 
            if i>=m or j>=n:
                return float('inf')
                #base case 2 when the got the output 
            if i==m-1 and j==n-1:
                return grid[i][j]
            if (i,j) in dp :
                return dp[(i,j)]
            r=solve(i,j+1)
            d=solve(i+1,j)
            dp[(i,j)]=grid[i][j]+min(r,d)
            return dp[(i,j)]
        return solve(0,0)