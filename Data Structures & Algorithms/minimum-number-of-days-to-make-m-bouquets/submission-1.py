class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:
        def isValid(wait):
            remaining_bouqets = m
            remaining_flowers = k
            for bloom_day in bloomDay:
                if bloom_day <= wait:
                    remaining_flowers -= 1
                else:
                    remaining_flowers = k
                    
                if remaining_flowers == 0:
                    remaining_flowers = k
                    remaining_bouqets -= 1
                if remaining_bouqets == 0:
                    return True

            return False

        
        l, r = min(bloomDay), max(bloomDay)
        while l < r:
            middle = (l + r) // 2
            if isValid(middle):
                r = middle
            else:
                l = middle + 1 

        return r if isValid(r) else -1