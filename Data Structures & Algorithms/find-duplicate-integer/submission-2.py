class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = nums[0]
        fast = nums[0]

        #Floyd algorithm phase 1: detect the cycle
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        #Phase 2: find the cycle entrance
        slow = nums[0]

        while slow!=fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow

        

        