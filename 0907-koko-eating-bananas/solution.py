import math
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        b = 1
        w = max(piles)
        min_bananas = w
        while w >= b:
            m = math.ceil((b + w) / 2)
            mh= self.hours(piles, m)
            if mh <= h:
                min_bananas = min(min_bananas, m)
                w = m - 1
            else:
                b = m + 1
        return min_bananas
 
    def hours(self, piles, n):
        counter = 0
        for i in range(len(piles)):
            counter += math.ceil(piles[i] / n)
        return counter
