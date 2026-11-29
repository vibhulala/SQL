class Solution:
    def timeRequiredToBuy(self, tickets, k):
        t = 0

        for i in range(len(tickets)):
            if i <= k:
                t += min(tickets[i], tickets[k])
            else:
                t += min(tickets[i], tickets[k] - 1)

        return t
        