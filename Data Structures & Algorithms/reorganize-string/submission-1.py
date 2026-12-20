class Solution:
    def reorganizeString(self, s: str) -> str:
        heap = [(-count, char) for char, count in Counter(s).items()]
        heapq.heapify(heap)

        res = []
        prev_count, prev_char = 0, ""  # letter held out for one turn

        while heap:
            count, char = heapq.heappop(heap)
            res.append(char)

            if prev_count < 0:
                heapq.heappush(heap, (prev_count, prev_char))

            prev_count, prev_char = count + 1, char

        return "".join(res) if len(res) == len(s) else ""