class Solution:
    def reorganizeString(self, s: str) -> str:
        heap = []
        freqs = Counter(s)
        for char, count in freqs.items():
            heapq.heappush(heap, (-count, char))

        res = []
        while heap:
            # top of heap is last placed char
            cur_count = cur_char = None
            if res and heap[0][1] == res[-1]:
                cur_count, cur_char = heapq.heappop(heap)
                if not heap:
                    return ""

              
            count, char = heapq.heappop(heap)
            res.append(char)
            if count + 1 != 0:
                heapq.heappush(heap, (count + 1, char))
            if cur_char:
                heapq.heappush(heap, (cur_count, cur_char))

        if len(res) != len(s):
            return ""
        return "".join(res)

