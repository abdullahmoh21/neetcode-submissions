class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = defaultdict(list)
        for u, v in tickets:
            heapq.heappush(adj[u], v)
        
        res = []
        def dfs(prev, cur):  
            while adj[cur]:
                next_hop = heapq.heappop(adj[cur])
                dfs(cur, next_hop)

            res.append(cur)


        dfs(None, "JFK")

        # will reverse ik
        return res[::-1]