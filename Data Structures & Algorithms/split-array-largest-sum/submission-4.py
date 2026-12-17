class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        n = len(nums)

        i, j = max(nums), sum(nums)

        while i<j:
            mid = (i+j)//2

            split = 1
            suma = 0

            for num in nums:

                if suma + num > mid:
                    split+=1
                    suma = 0
                suma+=num

            if split > k:
                i = mid + 1
            else:
                j = mid
        return i
