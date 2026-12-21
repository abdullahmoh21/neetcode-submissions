class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        net_changes = [0 for _ in range(1000)]
        for p, from_, to in trips:
            net_changes[from_] += p
            net_changes[to] += -p
        
        passengers = 0
        for gain in net_changes:
            passengers += gain
            if passengers > capacity:
                return False
        return True
