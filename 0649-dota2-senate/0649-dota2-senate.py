from collections import deque
class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        n=len(senate)
        radiant=deque()
        dire=deque()
        #now we are going to store original indices 
        for i in range (n):
            if senate[i]=='R':
                radiant.append(i)
            else:
                dire.append(i)
        #continuing untill one party is eleminated 
        while radiant and dire:
            r=radiant.popleft()
            d=dire.popleft()
            if r<d:
                radiant.append(r+n)
            else:
                dire.append(r+n)
        return 'Radiant' if radiant else 'Dire' 

        