class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums) + 1)]

        for num, freq in Counter(nums).items():
            buckets[freq].append(num)
        
        res = []
        for idx in range(len(buckets)-1, -1, -1):
            for num in buckets[idx]:
                res.append(num)
                if len(res) == k:
                    return res
            

