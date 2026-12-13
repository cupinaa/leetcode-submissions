# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        curr1 = head
        m = 0
        while curr1:
            curr1 = curr1.next
            m += 1
        dummy = ListNode()
        tail = dummy
        curr2 = head
        k = m - n
        while k:
            tail.next = curr2
            tail = tail.next
            curr2 = curr2.next
            k -= 1
        tail.next = curr2.next
        return dummy.next

