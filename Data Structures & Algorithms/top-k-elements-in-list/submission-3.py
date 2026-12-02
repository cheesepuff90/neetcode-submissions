class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1

        group = []

        for key, value in count.items():
            group.append((value, key))

        group.sort(reverse=True)

        ans = []

        for i in range(k):
            ans.append(group[i][1])

        return ans