class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        #sorting by ending 
        intervals.sort(key=lambda x:x[1])
        removals=0
        prev_end=float('-inf')
        for s,e in intervals:
            if s>=prev_end:
                prev_end=e
            else:
                removals+=1
        return removals