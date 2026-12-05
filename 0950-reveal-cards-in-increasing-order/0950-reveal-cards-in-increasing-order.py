from collections import deque 
class Solution:
    def deckRevealedIncreasing(self, deck: list[int]) -> list[int]:
        cards = sorted(deck, reverse=True)
        q=deque()
        for card in cards :
            if q:
                q.appendleft(q.pop())
            q.appendleft(card)
        return list (q)

        