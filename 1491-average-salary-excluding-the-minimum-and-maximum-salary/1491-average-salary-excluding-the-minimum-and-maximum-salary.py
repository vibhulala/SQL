class Solution:
    def average(self, salary: list[int]) -> float:
        #brute force approach which include sorting technique
        '''
        salary.sort()
        remain=salary[1:-1]
        return sum(remain)/len(remain)
        '''
        #next approach will be of using without using sorting technique
        return (sum(salary)-min(salary)-max(salary))/(len(salary)-2)
