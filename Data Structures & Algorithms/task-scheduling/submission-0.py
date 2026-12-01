class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cnt = [0]*26
        for task in tasks:
            cnt[ord(task)-ord('A')] += 1
            
        max_cnt = max(cnt)
        n_freq = cnt.count(max_cnt) # number of most frequent tasks
        
        return max( (max_cnt-1)*(n+1)+n_freq, len(tasks) )