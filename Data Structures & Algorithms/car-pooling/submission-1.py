class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        netChange = [0] * 1000
        for p, from_, to_ in trips:
            netChange[from_] += p
            netChange[to_] -= p

        current_p = 0
        for delta in netChange:
            current_p += delta
            if current_p > capacity:
                return False
        return True
        