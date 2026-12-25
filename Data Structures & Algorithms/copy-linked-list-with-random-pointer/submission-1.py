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
        if head is None:
            return None
        
        hM ={}

        dummy_h = head
        hM[None] = None
        while dummy_h is not None:
            hM[dummy_h] = Node(dummy_h.val)
            dummy_h = dummy_h.next
        
        dummy_h = head

        while dummy_h is not None:
            hM[dummy_h].next = hM[dummy_h.next]
            hM[dummy_h].random = hM[dummy_h.random]
            dummy_h = dummy_h.next

        return hM[head]