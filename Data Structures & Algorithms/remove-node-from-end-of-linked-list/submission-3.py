# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        new = ListNode(0, head)
        slow = new
        fast = new

        #Move the fast node by n step
        for i in range(n):
            fast = fast.next
        
        #Then move slow and fast - ensures slow is nth node from the end
        while fast and fast.next:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next

        return new.next


        

        

        
        

        