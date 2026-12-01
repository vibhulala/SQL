class Solution:
    def numberOfMatches(self, n: int) -> int:
        #base case
        if n==1:
            return 0
        #recursive case
        return (n//2)+self.numberOfMatches((n+1)//2)