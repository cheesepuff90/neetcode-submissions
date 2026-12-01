class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        lst = []
        for c in s:
            if c.isalnum():
                lst.append(c.lower())
        

        i, j = 0, len(lst) - 1

        while i <= j:
            if lst[i] != lst[j]:
                return False
            
            i += 1
            j -= 1
        
        return True