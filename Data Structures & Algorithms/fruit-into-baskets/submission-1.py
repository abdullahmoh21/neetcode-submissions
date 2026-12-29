class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        window = deque()
        types = defaultdict(int)  # type counts
        max_len = 0
        for fruit in fruits:
            window.append(fruit)
            types[fruit] += 1

            while len(types) > 2:
                removed = window.popleft()
                types[removed] -= 1
                if types[removed] == 0:
                    del types[removed]

            max_len = max(max_len, len(window))
        return max_len


                
                