# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        new = ListNode(0, head)
        fast = new
        slow = new

        #move fast by n-1 nodes
        for i in range(n):
            fast = fast.next
        #move slow and fast at the same pace to create n gap from last node

        while fast and fast.next:
            slow = slow.next
            fast = fast.next

        #point slow pointer to the next node
        slow.next = slow.next.next

        return new.next

        

        
        