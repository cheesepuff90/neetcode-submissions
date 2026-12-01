class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []

        def dfs(i, cur, temp):
            if cur == target:
                ans.append(temp.copy())
                return

            if i >= len(nums) or cur > target:
                return

            temp.append(nums[i])
            cur += nums[i]
            dfs(i, cur, temp)
            temp.pop()
            cur -= nums[i]
            dfs(i + 1, cur, temp)
            

        dfs(0, 0, [])
        return ans