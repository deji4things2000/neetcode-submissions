class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        hm1 = {}
        hm2 = {}

        i = 0
        
        for j in range(len(s1)):
            hm1[s1[j]] = hm1.get(s1[j], 0) + 1
        
        for j in range(len(s2)):
            hm2[s2[j]] = hm2.get(s2[j], 0) + 1
            win = j-i+1

            if win > len(s1):
                hm2[s2[i]] -=1
                if hm2[s2[i]] == 0:
                    del hm2[s2[i]]
                i+=1
            
            if hm2 == hm1:
                return True
        return False

            
