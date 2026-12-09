class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        grouped = sorted(zip(position, speed), reverse=True)
        new_fleet = 0
        ans = 0

        for p, s in grouped:
            time = (target - p) / s

            if time > new_fleet:
                new_fleet = time
                ans += 1
        
        return ans


        # target = 12
        # 7, 4, 1, 0
        # 1, 2, 2, 7

        # 5, 4, 5.5, 5.5
        #    5