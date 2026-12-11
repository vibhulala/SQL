class Solution:
    def average(self, salary: list[int]) -> float:
        salary.sort()
        remain=salary[1:-1]
        return sum(remain)/len(remain)