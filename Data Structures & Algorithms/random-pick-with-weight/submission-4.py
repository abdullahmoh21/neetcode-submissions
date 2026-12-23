import random
class Solution:

    def __init__(self, w: List[int]):
        total = sum(w)
        probs = [wei/total for wei in w]

        self.cum_probs = []
        running_prob = 0
        for p in probs:
            running_prob += p
            self.cum_probs.append(running_prob)
        

    def pickIndex(self) -> int:
        rand = random.random()
        probs = self.cum_probs

        l, r = 0, len(probs)-1
        while l < r:
            middle = (l + r) // 2
            if probs[middle] >= rand:
                r = middle 
            else:
                l = middle + 1
        return r
            



        


# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()