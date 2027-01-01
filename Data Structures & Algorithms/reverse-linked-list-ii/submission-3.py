# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        new = ListNode(0,head)
        before = new

        #Move the pointer to the node before the left node
        for i in range(left-1):
            before = before.next

        curr = before.next
        tail = before.next # used for reverse link
        prev = None

        #reverse from left to right

        for i in range(left, right+1):
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        #connect the nodes
        before.next = prev
        tail.next = curr

        return new.next


        