from collections import deque

class Solution:
    def timeRequiredToBuy(self, tickets, k):
        q = deque(range(len(tickets)))
        time = 0

        while q:
            person = q.popleft()

            tickets[person] -= 1
            time += 1

            if tickets[person] > 0:
                q.append(person)
            elif person == k:
                return time