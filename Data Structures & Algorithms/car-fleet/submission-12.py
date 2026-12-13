class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        etas = [(target - p) / s for p, s in sorted(zip(position, speed))]

        fleets = len(position)
        stack = []
        for eta in etas:
            while stack and stack[-1] <= eta:
                stack.pop()
                fleets -= 1 
            stack.append(eta)

        return fleets
        