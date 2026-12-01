class Solution:
    def alternateDigitSum(self, n: int) -> int:
        #count the total number of digits 
        digits=len(str(n))
        #decide the rightmost digit sign 
        sign =1 if digits % 2 !=0 else -1
        def solve (n,sign):
            #Base case
            if n==0:
                return 0
            #ectracting the last digit 
            digit=n%10
            #recursive case 
            return sign * digit + solve(n//10,-sign)
        return solve(n,sign)