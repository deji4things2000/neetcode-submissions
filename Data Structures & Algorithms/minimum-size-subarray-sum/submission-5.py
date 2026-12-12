class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        suma = 0
        n = len(nums)
        i = 0
        mini = float('inf')

        for j in range(n):
            suma += nums[j]

            while suma >= target:
                win = j-i+1
                mini = min(mini, win)
                suma-=nums[i]
                i+=1
        return mini if mini!=float('inf') else 0 
            
        