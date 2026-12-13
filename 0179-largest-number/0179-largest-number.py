from functools import cmp_to_key
class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        #converting integers into string
        nums=list(map(str,nums))
        #custom comparator 
        def compare(a,b):
            if a+b>b+a:
                return -1
            elif b+a>a+b:
                return 1
            else:
                return 0
        #sort using custom comparison
        nums.sort(key=cmp_to_key(compare))
        #handle edge case
        if nums[0]=='0':
            return "0"
        return "".join(nums)
        