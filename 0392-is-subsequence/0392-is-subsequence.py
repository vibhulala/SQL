class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        def solve(i,j):
            #base case 1 - all characters of s matched 
            if i==len(s):
                return True 
            #base case 2- t is exhausted 
            if j== len(t):
                return False 
            #if characters matched , move both pointers 
            if s[i]==t[j]:
                return solve(i+1,j+1)
            #if they dont match ,move only j 
            return solve(i,j+1)
        return solve(0,0)
            