
class Solution:
    def isPowerOfThree(self, n: int) -> bool:

        # Base Case 1: 1 is a power of 3
        if n == 1:
            return True

        # Base Case 2: Invalid number
        if n <= 0 or n % 3 != 0:
            return False

        # Recursive Case
        return self.isPowerOfThree(n // 3)
