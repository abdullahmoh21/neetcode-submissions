from collections import Counter

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        count = Counter(hand)

        for num in sorted(count):
            if count[num] == 0:
                continue

            freq = count[num]

            for next_num in range(num, num + groupSize):
                if count[next_num] < freq:
                    return False

                count[next_num] -= freq

        return True