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
        if not head:
            return None

        curr = head
        while curr:
            copy = Node(curr.val)
            copy.next = curr.next
            curr.next = copy
            curr = curr.next.next
        
        curr = head
        while curr and curr.next:
            if curr.random:
                curr.next.random = curr.random.next
            else:
                curr.next.random = None
            curr = curr.next.next

        copy_head = head.next
        curr = head
        while curr:
            copy = curr.next
            curr.next = curr.next.next
            if copy.next and copy.next.next:
                copy.next = copy.next.next
            curr = curr.next
        
        return copy_head

