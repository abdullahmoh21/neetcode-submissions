import heapq
from collections import defaultdict
from typing import List

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        for u, v, c in times:
            adj[u].append((v, c))
        
        dist = {}
        heap = []
        heapq.heappush(heap, (0, k))

        while heap:
            cost, nei = heapq.heappop(heap)

            if nei in dist:
                continue
            dist[nei] = cost
            
            for v, c in adj[nei]:
                heapq.heappush(heap, (cost + c, v))
        
        return max(dist.values()) if len(dist) == n else -1





        