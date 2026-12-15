class Solution:
    def haveConflict(self, event1: list[str], event2: list[str]) -> bool:
        '''
        s1=self.convert(event1[0])
        e1=self.convert(event1[1])
        s2=self.convert(event2[0])
        e2=self.convert(event2[1])
        if e1<s2 or e2<s1:
            return False
        return True 
    def convert(self,time):
        hours,minutes=map(int,time.split(":"))
        return hours*60+minutes
        '''
        return event1[0] <=event2[1] and event2[0]<=event1[1]