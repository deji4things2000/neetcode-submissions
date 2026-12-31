"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        hm = {}
        curr = head
        #create a copy of the node in the hashmap
        
        while curr:
            hm[curr] = Node(curr.val)
            curr = curr.next

        #assign pointers to each node

        curr = head

        while curr:
            copy = hm[curr]
            copy.next = hm.get(curr.next)
            copy.random = hm.get(curr.random)
            curr = curr.next

        return hm.get(head)
        