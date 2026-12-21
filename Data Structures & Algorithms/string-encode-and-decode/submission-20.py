class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''
        for s in strs:
            res += str(len(s))
            res += '#'
            res += s
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        
        i = 0
        res = []
        while i < len(s):
            # print(s[i], s[i].isnumeric(), s[i+1], s[i+1] != '#')
            curr = s[i]
            while curr.isnumeric() and s[i+1] != '#':
                i += 1
                curr += s[i]
            i += 2
            print("curr, i:", curr, i)
            decoded = ''
            for j in range((int(curr))):
                print(s[i])
                decoded += s[i]
                i += 1
            res.append(decoded)
        return res
             
