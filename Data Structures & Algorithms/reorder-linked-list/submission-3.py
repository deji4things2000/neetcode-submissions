# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #find the midpoint
        slow = head 
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        #Break the linkedlist into two
        second = slow.next
        slow.next = None


        #Reverse the second linkedlist
        prev = None
        curr = second

        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp
        
        second = prev
        first = head

        while second:
            tmp1 = first.next
            tmp2 = second.next

            first.next = second
            second.next = tmp1

            first = tmp1
            second = tmp2

            







        