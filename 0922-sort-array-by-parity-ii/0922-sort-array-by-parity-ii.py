class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        '''
        brute force approach has one drawback that it uses extra space of 0(n) complexity
        even=[]
        odd=[]
        for i in nums:
            if i%2==0:
                even.append(i)
            else:
                odd.append(i)
        res=[]
        for i in range(len(even)):
            res.append(even[i])
            res.append(odd[i])
        return res
        '''
        even=0
        odd=1
        n=len(nums)
        while even<n and odd<n:
            #find incorrect even index
            while even < n and nums[even]% 2 ==0:
                even+=2
            #find incorrect odd index 
            while odd<n and nums[odd]%2==1:
                odd+=2
            #swap misplaced elements
            if even<n and odd<n:
                nums[even],nums[odd]=nums[odd],nums[even]
        return nums
