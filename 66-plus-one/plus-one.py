class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        for j in range(len(digits)-1, -1, -1):
            if digits[j] + 1 < 10:
                digits[j] += 1
                return digits
            digits[j] = 0
        digits.insert(0,1)
        return digits