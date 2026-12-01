class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        #recursive function to calculate the digit sum 
        def harshad(x):
            #base case 
            if x==0:
                return 0
            #recursive case 
            return (x%10)+harshad(x//10)
        #calculate sum of digits
        total=harshad(x)
        #check divisibility 
        if x%total==0:
            return total
        return -1