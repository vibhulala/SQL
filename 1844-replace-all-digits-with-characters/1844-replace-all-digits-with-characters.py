class Solution:
    def replaceDigits(self, s: str) -> str:
        res=''
        for i in range(len(s)):
            if i %2==0:
                res+=s[i]
            else:
                shift=chr(ord(s[i-1])+int(s[i]))
                res+=shift
        return res