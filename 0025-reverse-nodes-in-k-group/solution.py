class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        dummy = ListNode(0, head)
        prev = dummy
        curr = head
        while curr:
            curr2 = curr
            counter2 = 0
            while curr2 and counter2 < k:
                curr2 = curr2.next
                counter2 += 1
            if counter2 >= k:
                group_start = curr
                prev2 = curr2
                counter = 0
                while counter < k:
                    nxt = curr.next
                    curr.next = prev2
                    prev2 = curr
                    curr = nxt
                    counter += 1
                prev.next = prev2
                prev = group_start
            else:
                break

        return dummy.next
