class Solution:
    def isValid(self, s: str) -> bool:
        hm = {')': '(', '}': '{', ']': '['}

        stack = []

        for c in s:
            if c in hm:
                if stack and stack[-1] == hm[c]:
                    stack.pop(-1)
                else:
                    return False
            else:
                stack.append(c)

        return False if stack else True