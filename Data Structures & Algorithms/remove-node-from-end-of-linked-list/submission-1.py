# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #Create dummy node
        new = ListNode(0, head)

        fast = new
        slow = new

        #move fast ahead by n nodes
        while n>0:
            fast = fast.next
            n-=1

        #Move both pointers under fast reaches the last node
        while fast and fast.next:
            slow = slow.next
            fast = fast.next

        #Remove the target node
        slow.next = slow.next.next

        return new.next

        



        