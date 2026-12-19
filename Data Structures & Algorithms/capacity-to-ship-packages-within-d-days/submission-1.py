class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def daysNeeded(capacity):
            sum_ = 0
            days = 1
            for wei in weights:
                sum_ += wei
                if sum_ > capacity:
                    sum_ = wei
                    days += 1
            return days
            
        l, r = max(weights), sum(weights)
        while l < r:
            middle = (l + r) // 2
            if daysNeeded(middle) <= days:
                r = middle
            else:
                l = middle + 1
        return r