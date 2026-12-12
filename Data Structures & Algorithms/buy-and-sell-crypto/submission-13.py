class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        nums = prices
        n = len(nums)
        i = 0
        maxi = 0
        for j in range(i+1, n):
            if nums[i] < nums[j]:
                diff = nums[j] - nums[i]
                maxi = max(maxi, diff)
            else:
                i = j
        return maxi


        