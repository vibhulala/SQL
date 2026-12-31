class Solution:
    def isThree(self, n: int) -> bool:
        r=int(n**0.5)
        if r<2:
            return False
        if r*r!=n:
            return False
        for i in range(2,int(r**0.5)+1):
            if r%i==0:
                return False
        return True