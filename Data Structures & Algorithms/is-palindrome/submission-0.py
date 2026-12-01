class Solution:
    def isPalindrome(self, s: str) -> bool:
        lst = []

        for c in s:
            if c.isalnum():
                lst.append(c.lower())

        print(lst)

        start, end = 0, len(lst) - 1

        while start < end:
            if lst[start] != lst[end]:
                return False
            start += 1
            end -= 1

        return True