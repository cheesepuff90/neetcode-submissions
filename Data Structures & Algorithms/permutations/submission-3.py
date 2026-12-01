class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []
        track = [False] * len(nums)

        def bt(temp):
            if len(temp) == len(nums):
                ans.append(temp.copy())
                return

            for i in range(len(nums)):
                if not track[i]:
                    temp.append(nums[i])
                    track[i] = True
                    bt(temp)
                    temp.pop()
                    track[i] = False
        
        bt([])
        return ans