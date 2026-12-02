class Solution:

    def encode(self, strs: List[str]) -> str:
        sizes = []
        ret = []

        for s in strs:
            sizes.append(len(s))
        
        for size in sizes:
            ret.append(str(size))
            ret.append(",")
        
        ret.append("#")
        ret.extend(strs)

        return ''.join(ret)
        

    def decode(self, s: str) -> List[str]:
        sizes = []

        temp = ""
        start = 0

        for i, c in enumerate(s):
            if c == "#":
                start = i + 1
                break
            elif c == ",":
                sizes.append(int(temp))
                temp = ""
            else:
                temp += c

        ans = []
        for size in sizes:
            ans.append(s[start:start+size])
            start += size

        return ans
