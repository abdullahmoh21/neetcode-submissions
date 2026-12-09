class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        net_gain = [gas - cost for gas, cost in zip(gas, cost)]
        if sum(net_gain) < 0:   # valid solution can't exist
            return -1
        
        starts = [idx for idx, gain in sorted(enumerate(net_gain), key= lambda x: x[1]) if gain >= 0]
        visited = set()
        for start in reversed(starts):
            if start in visited:
                continue

            cur = start
            tank = 0
            while True:
                tank += gas[cur]    # fill up
                
                next_hop = cost[cur]
                if next_hop > tank:
                    tmp = start
                    while cur != tmp:
                        visited.add(tmp)
                        tmp = (tmp + 1) % len(gas)
                    break
                
                tank -= next_hop    # go to next station


                cur = (cur + 1) % len(gas)
                if cur == start:
                    return start
            