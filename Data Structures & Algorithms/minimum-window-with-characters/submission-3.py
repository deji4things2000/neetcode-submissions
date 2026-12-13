class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""

        hm = {}

        for i in range(len(t)):
            hm[t[i]] = hm.get(t[i],0) + 1

        res = ""
        i = 0
        min_l = float('inf')

        for j, char in enumerate(s):
            if char in hm:
                hm[char] -= 1
            while all(count<=0 for count in hm.values()):
                if (j-i+1) < min_l:
                    min_l = (j-i+1)
                    res = s[i:j+1]
                if s[i] in hm:
                    hm[s[i]] +=1
                i+=1
        return res



        