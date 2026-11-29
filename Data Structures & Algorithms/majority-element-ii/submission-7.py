class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        hm = {}

        for num in nums:
            hm[num] =hm.get(num, 0) + 1

        n = len(nums)
        res = []
        for k, v in hm.items():
            if v > n//3:
                res.append(k)
        return res
        