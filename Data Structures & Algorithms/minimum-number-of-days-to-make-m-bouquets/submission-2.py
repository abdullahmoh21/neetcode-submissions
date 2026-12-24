class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:
        def can_make(day):
            bouquets = streak = 0
            for bloom in bloomDay:
                streak = streak + 1 if bloom <= day else 0
                if streak == k:
                    bouquets += 1
                    streak = 0
            return bouquets >= m

        
        l, r = min(bloomDay), max(bloomDay)
        while l < r:
            middle = (l + r) // 2
            if can_make(middle):
                r = middle
            else:
                l = middle + 1 

        return r if can_make(r) else -1