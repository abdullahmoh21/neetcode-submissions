class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixes = defaultdict(int)
        prefixes[0] = 1
        running_sum = res = 0
        for n in nums:
            running_sum += n
            needed = running_sum - k
            
            res += prefixes[needed]
            prefixes[running_sum] += 1

        return res


