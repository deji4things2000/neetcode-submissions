class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        n = len(arr)
        i, j = 0, n-1

        while (j-i+1) > k:
            a = arr[i]
            b = arr[j]

            if abs(a-x) <= abs(b-x) and a < b:
                j-=1
            else:
                i+=1
        return arr[i:j+1]
            