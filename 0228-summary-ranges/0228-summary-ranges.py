class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        if  not nums:
            return []
        res=[]
        n=len(nums)
        s=0#start 
        for i in range(n-1):
            if nums[i+1]!=nums[i]+1:
                if s==i:
                    res.append(str(nums[s]))
                else:
                    res.append(str(nums[s]) + "->" + str(nums[i]))
                s=i+1
        #for last number 
        if s==n-1:
            res.append(str(nums[s]))
        else:
            res.append(str(nums[s]) + "->" + str(nums[n-1]))
        return res