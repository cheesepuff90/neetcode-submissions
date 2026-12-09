class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        group = sorted(zip(position, speed), reverse=True)

        ans = 0
        fleet = 0

        for p, s in group:
            steps = (target - p)/s

            if steps > fleet:
                ans += 1
                fleet = steps
        
        return ans