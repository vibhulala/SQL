class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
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