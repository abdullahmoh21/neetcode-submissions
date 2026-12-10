class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        cur = [0, 0, 0]
        for t in triplets:
            if any(t[i] > target[i] for i in range(3)):
                continue
            for i in range(3):
                cur[i] = max(cur[i], t[i])
            if cur == target:
                return True
        return False

    




        # if a triplets sum is greater than target's sum no operation can make it valid
        # filtered = [(idx, t) for idx, t in enumerate(triplets) if sum(t) <= sum(target)]
        # print(filtered)
        # for i, triplet_i in filtered:
        #     if triplet_i == target:
        #         return True
        #     for j, triplet_j in filtered[i:]:
        #         max_triplet = [max(i, j) for i, j in zip(triplet_i, triplet_j)]
        #         if max_triplet == target:
        #             return True

        # return False
                