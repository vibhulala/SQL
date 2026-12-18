class Solution:
    def missingInteger(self, nums: List[int]) -> int:
        total=nums[0]
        #finding the sequential sum 
        for i in range (1,len(nums)):
            if nums[i]==nums[i-1]+1:
                total+=nums[i]
            else:
                break
        #now finding the smallest missing integer 
        while total in  nums:
            total+=1
        return total 