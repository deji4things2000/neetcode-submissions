class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        nset = set()
        n = len(s)
        i = 0
        maxi = 0

        for j in range(n):
            while s[j] in nset:
                nset.remove(s[i])
                i+=1
            nset.add(s[j])
            maxi = max(maxi, j-i+1)
        return maxi
        