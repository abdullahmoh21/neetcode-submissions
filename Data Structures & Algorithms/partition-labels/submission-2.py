class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        freq = Counter(s)
        res = []
        cur, cur_len = set(), 0
        for c in s:
            cur.add(c)
            freq[c] -= 1
            cur_len += 1
            if all(freq[char] == 0 for char in cur):
                res.append(cur_len)
                cur.clear()
                cur_len = 0

        return res
                
        
