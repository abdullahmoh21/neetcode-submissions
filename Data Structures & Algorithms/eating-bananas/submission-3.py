class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def timeTaken(k):
            hours = 0
            for bananas in piles:
                if bananas > k:
                    hours += math.ceil(bananas / k)
                else:
                    hours += 1
            return hours
        
        l, r = 1, max(piles)
        while l < r:
            middle = (l + r) // 2
            time = timeTaken(middle)

            if time <= h:
                r = middle
            else:
                l = middle + 1 

        return l
                