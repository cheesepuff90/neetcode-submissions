class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = {}
        for task in tasks:
            count[task] = count.get(task, 0) + 1
        
        maxFreq = max(count.values())
        maxFreqRep = 0
        for num in count.values():
            if num == maxFreq:
                maxFreqRep += 1
        
        return max((n + 1) * (maxFreq - 1) + maxFreqRep, len(tasks))
