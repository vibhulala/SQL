class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        '''
        this is your brute force approach in which we are using nested loops 
        count=0
        for x in arr1:
            valid=True
            for y in arr2:
                if abs(x-y)<=d:
                    valid=False
                    break
            if valid:
                count+=1
        return count
        '''
        #most pythonic apporach 
        return sum(all(abs(x-y)>d for y in arr2 )for x in arr1)
        #all() ->tabhi True return karta hai jab saari conditions True hon.
        #sun()-> True values ko 1 aur False values ko 0 ki tarah count karta hai.
                