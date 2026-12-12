class Solution:
    def maxIceCream(self, costs: list[int], coins: int) -> int:
        costs.sort()
        c=0
        for cost in costs:
            if cost>coins:
                break
            coins-=cost
            c+=1
        return c