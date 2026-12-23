class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:
        def canMutate(gene, mutated):
            diff = 0
            for g, m in zip(gene, mutated):
                if g != m:
                    diff += 1
            return diff == 1

        if endGene == startGene:
            return 0
        elif endGene not in bank:
            return -1
  
        q, visited = deque(), set()
        q.append((startGene, 0))
        while q:
            gene, ops = q.popleft()

            if gene == endGene:
                return ops

            for mutated in bank:
                if canMutate(gene, mutated) and mutated not in visited:
                    q.append((mutated, ops + 1))
                    visited.add(mutated)
        return -1
