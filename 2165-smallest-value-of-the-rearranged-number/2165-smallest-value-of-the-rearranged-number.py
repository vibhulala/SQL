
class Solution:
    def smallestNumber(self, num: int) -> int:

        # Check whether number is negative
        if num < 0:
            digits = sorted(str(abs(num)), reverse=True)
            return -int("".join(digits))

        # Positive number
        digits = sorted(str(num))

        # Find first non-zero digit
        for i in range(len(digits)):
            if digits[i] != '0':
                digits[0], digits[i] = digits[i], digits[0]
                break

        return int("".join(digits))
