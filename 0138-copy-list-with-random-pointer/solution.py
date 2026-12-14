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
        curr = head
        d = {}
        while curr:
            copy = Node(curr.val)
            d[curr] = copy
            curr = curr.next
        for k, v in d.items():
            v.next = d.get(k.next)
            v.random = d.get(k.random)
        return d.get(head)

