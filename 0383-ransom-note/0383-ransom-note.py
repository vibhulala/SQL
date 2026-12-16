class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        available=list(magazine)
        for i in ransomNote:
            if i in available:
                available.remove(i)
            else:
                return False
        return True