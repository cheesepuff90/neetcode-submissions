class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        self.ans = []
        
        def bt(curSet):
            if len(curSet) == len(nums):
                self.ans.append(curSet.copy())
                return

            for num in nums:
                if num in curSet:
                    continue

                curSet.append(num)
                bt(curSet)
                curSet.pop()

        
        bt([])
        return self.ans