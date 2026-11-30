class Solution:
    def countOperations(self, num1: int, num2: int) -> int:
        #Base case 
        if num1==0 or num2==0:
            return 0
        #Recursive case 1
        if num1>=num2:
            return 1+self.countOperations(num1-num2,num2)
        #recursive case 2
        else:
            return 1+self.countOperations(num1,num2-num1)