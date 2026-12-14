
class Solution:
    def shiftingLetters(self, s: str, shifts: List[int]) -> str:

        chars = list(s)
        total_shift = 0

        for i in range(len(s) - 1, -1, -1):

            total_shift = (total_shift + shifts[i]) % 26

            chars[i] = chr(
                (ord(chars[i]) - ord('a') + total_shift) % 26
                + ord('a')
            )

        return ''.join(chars)
