# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        new = ListNode(0, head)
        curr = new

        for i in range(left-1):
            curr = curr.next

        cur = curr.next

        for _ in range(left, right):
            move = cur.next
            cur.next = move.next
            move.next = curr.next
            curr.next = move
        
        return new.next

        


