class Solution:
    def sumOfMultiples(self, n: int) -> int:
        def solve(current_num,total):
            #base case
            if current_num==0:
                return total
            #check divisibility
            if (current_num % 3 == 0 or
                current_num % 5 == 0 or
                current_num % 7 == 0):
                total+=current_num
            #recursive call
            return solve(current_num-1,total)
        return solve(n,0)