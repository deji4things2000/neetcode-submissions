class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hm = {}
        n = len(s)
        i = 0
        maxi = 0
        for j in range(n):
            hm[s[j]] = hm.get(s[j], 0) + 1
            maxv = max(hm.values())
            win = (j-i+1)
            diff = win - maxv

            if diff > k:
                hm[s[i]] -=1
                i+=1
            else:
                maxi = max(maxi, win)
        return maxi