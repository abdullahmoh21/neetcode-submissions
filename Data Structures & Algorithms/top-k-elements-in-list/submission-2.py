class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = sorted(list(Counter(nums).items()), key= lambda x: x[1], reverse=True)
        
        res = []
        for num, _ in freq:
            res.append(num)
            if len(res) == k:
                return res
