class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []
        nums.sort()

        for i, num in enumerate(nums):
            if num > 0:
                break

            if i > 0 and num == nums[i - 1]:
                continue

            j, k = i+1, len(nums)-1
            target = 0 - num

            while j < k:
                cur = nums[j] + nums[k]

                if cur < target:
                    j += 1
                    
                elif cur > target:
                    k -= 1
                
                else:
                    ans.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1

                    while j < k and nums[j] == nums[j-1]:
                        j += 1
                    while j < k and nums[k] == nums[k+1]:
                        k -= 1
        
        return ans